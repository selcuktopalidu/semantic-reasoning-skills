#!/usr/bin/env python3
"""
Build the repository from its sources.

  python tools/build.py            write every generated file
  python tools/build.py --check    regenerate in memory and fail if a committed file is stale (CI)

What it does
  1. Syncs shared/ into every skill: the reference files, scripts/rgraph.py, the JSON Schema,
     and the SHARED blocks inside each SKILL.md (between "<!-- BEGIN SHARED: name -->" and
     "<!-- END SHARED: name -->"); the group references in shared/references-<group>/ go to the
     members of that group, and scripts/model_audit.py to the skills that use it.
  2. Validates every skill against the Agent Skills specification (name, description, allowed
     fields) and checks that every file a SKILL.md mentions exists.
  3. Checks every example graph with rgraph.py and fills the generated blocks of the example
     pages, README.md and the papers: mermaid-, outline-, check- and xai-<graph> for a graph,
     model- and audit-<model> for a model in examples/models/.
  4. Writes portable/<skill>/instructions.md and knowledge.md for assistants that take custom
     instructions and knowledge files instead of Agent Skills.
  5. Writes dist/<skill>.zip for upload to Claude (Customize > Skills) or ChatGPT (Skills).
  6. Writes .claude-plugin/marketplace.json for Claude Code.

Edit shared/ and skills/<name>/SKILL.md (plus that skill's own references and scripts);
everything else listed above is generated.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "shared"
SKILLS = ROOT / "skills"
EXAMPLES = ROOT / "examples"
PORTABLE = ROOT / "portable"
DIST = ROOT / "dist"
REPO_URL = "https://github.com/selcuktopalidu/semantic-reasoning-skills"
AUTHOR = "Prof. Dr. Selçuk Topal"

sys.path.insert(0, str(SHARED / "scripts"))          # source of truth for rgraph.py and model_audit.py
import rgraph  # noqa: E402
import model_audit  # noqa: E402

# example graphs produced by the model checker from a model file
MODEL_EXAMPLES = {"game-logic-workflow-audit": "vault-level.json"}

NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9]|-(?!-))*[a-z0-9]$|^[a-z0-9]$")
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SHARED_BLOCK = re.compile(r"(<!-- BEGIN SHARED: ([a-z0-9-]+) -->)(.*?)(<!-- END SHARED: \2 -->)", re.S)
GEN_BLOCK = re.compile(r"(<!-- BEGIN GENERATED: ([a-z0-9-]+) -->)(.*?)(<!-- END GENERATED: \2 -->)", re.S)
INSTRUCTION_LIMIT = 8000  # Custom GPT / Copilot agent instruction fields
ZIP_DATE = (1980, 1, 1, 0, 0, 0)

PLUGIN_ORDER = [
    "semantic-reasoning-graph", "legal-reasoning", "medical-reasoning", "financial-reasoning",
    "islamic-finance-reasoning", "proof-and-problem-solving", "game-logic-workflow-audit",
    "code-audit", "osint-analysis", "rwa-smart-contract-audit", "stablecoin-audit",
    "blockchain-wallet-audit", "tokenomics-audit", "islamic-smart-contract-audit",
    "public-law-reasoning", "administrative-law-reasoning", "hospital-management",
    "university-management", "startup-management", "bank-personnel-management",
    "swot-analysis", "persona-analysis", "educational-ai-agent-selection",
]

# Reference files shared by a group of skills live in shared/references-<group>/ and are copied
# into the references/ folder of every member, like the files in shared/references/.
BLOCKCHAIN = ["rwa-smart-contract-audit", "stablecoin-audit", "blockchain-wallet-audit",
              "tokenomics-audit", "islamic-smart-contract-audit"]
MANAGEMENT = ["hospital-management", "university-management", "startup-management",
              "bank-personnel-management", "swot-analysis", "persona-analysis",
              "educational-ai-agent-selection"]
GROUPS = {
    "code": ["code-audit"] + BLOCKCHAIN,                                   # audit-checklists.md
    "islamic": ["islamic-finance-reasoning", "islamic-smart-contract-audit"],  # islamic-finance-methods.md
    "blockchain": BLOCKCHAIN,                                              # smart-contract-security.md
    "law": ["legal-reasoning", "public-law-reasoning", "administrative-law-reasoning"],  # legal-methods.md
    "management": MANAGEMENT,                                              # management-methods.md
}
# skills that ship the explicit-state model checker shared/scripts/model_audit.py
MODEL_AUDIT_SKILLS = ["game-logic-workflow-audit"] + BLOCKCHAIN


class Build:
    def __init__(self, check_only):
        self.check_only = check_only
        self.outputs = {}      # Path -> bytes
        self.problems = []
        self.notes = []

    # -- output bookkeeping ------------------------------------------------------
    def put(self, path, data):
        if isinstance(data, str):
            data = data.encode("utf-8")
        self.outputs[Path(path)] = data

    def fail(self, msg):
        self.problems.append(msg)

    # -- frontmatter ---------------------------------------------------------------
    @staticmethod
    def split_frontmatter(text):
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.S)
        if not m:
            return None, text
        return m.group(1), m.group(2)

    @staticmethod
    def parse_yaml(fm):
        try:
            import yaml  # type: ignore
            data = yaml.safe_load(fm)
            return data if isinstance(data, dict) else None
        except ImportError:
            data, current = {}, None
            for line in fm.splitlines():
                if not line.strip():
                    continue
                if line.startswith("  ") and current:
                    k, _, v = line.strip().partition(":")
                    data[current][k.strip()] = v.strip().strip('"')
                    continue
                k, _, v = line.partition(":")
                k, v = k.strip(), v.strip()
                if v == "":
                    data[k] = {}
                    current = k
                else:
                    data[k] = v.strip('"')
                    current = None
            return data

    # -- step 1: sync ------------------------------------------------------------------
    def sync_skill(self, skill_dir):
        snippets = {p.stem: p.read_text(encoding="utf-8").strip() for p in (SHARED / "snippets").glob("*.md")}
        md_path = skill_dir / "SKILL.md"
        text = md_path.read_text(encoding="utf-8")

        def fill(m):
            name = m.group(2)
            if name not in snippets:
                self.fail("%s: unknown shared block %r" % (md_path.relative_to(ROOT), name))
                return m.group(0)
            return "%s\n%s\n%s" % (m.group(1), snippets[name], m.group(4))

        new_text = SHARED_BLOCK.sub(fill, text)
        self.put(md_path, new_text)
        for ref in sorted((SHARED / "references").glob("*.md")):
            self.put(skill_dir / "references" / ref.name, ref.read_bytes())
        self.put(skill_dir / "scripts" / "rgraph.py", (SHARED / "scripts" / "rgraph.py").read_bytes())
        if skill_dir.name in MODEL_AUDIT_SKILLS:
            self.put(skill_dir / "scripts" / "model_audit.py", (SHARED / "scripts" / "model_audit.py").read_bytes())
        for group, members in GROUPS.items():
            if skill_dir.name in members:
                for ref in sorted((SHARED / ("references-" + group)).glob("*.md")):
                    self.put(skill_dir / "references" / ref.name, ref.read_bytes())
        self.put(skill_dir / "assets" / "srg.schema.json", (SHARED / "assets" / "srg.schema.json").read_bytes())
        return new_text

    # -- step 2: validate ------------------------------------------------------------
    def validate_skill(self, skill_dir, text):
        rel = skill_dir.relative_to(ROOT)
        fm, body = self.split_frontmatter(text)
        if fm is None:
            self.fail("%s: SKILL.md has no YAML frontmatter" % rel)
            return None, body
        meta = self.parse_yaml(fm)
        if meta is None:
            self.fail("%s: frontmatter is not a mapping" % rel)
            return None, body
        extra = set(meta) - ALLOWED_FIELDS
        if extra:
            self.fail("%s: frontmatter fields not in the spec: %s" % (rel, ", ".join(sorted(extra))))
        name = str(meta.get("name", ""))
        if not (1 <= len(name) <= 64 and NAME_RE.match(name)):
            self.fail("%s: invalid name %r" % (rel, name))
        if name != skill_dir.name:
            self.fail("%s: name %r must match the folder name" % (rel, name))
        if any(w in name for w in ("claude", "anthropic")):
            self.fail("%s: name must not contain reserved words" % rel)
        desc = str(meta.get("description", ""))
        if not 1 <= len(desc) <= 1024:
            self.fail("%s: description must have 1-1024 characters (has %d)" % (rel, len(desc)))
        if "<" in desc or ">" in desc:
            self.fail("%s: description must not contain angle brackets" % rel)
        comp = meta.get("compatibility")
        if comp is not None and not (1 <= len(str(comp)) <= 500):
            self.fail("%s: compatibility must have 1-500 characters" % rel)
        md = meta.get("metadata")
        if md is not None and (not isinstance(md, dict) or not all(isinstance(v, str) for v in md.values())):
            self.fail("%s: metadata must map strings to strings" % rel)
        if len(body.splitlines()) > 500:
            self.fail("%s: SKILL.md body is over 500 lines" % rel)
        for ref in sorted(set(re.findall(r"\b((?:references|scripts|assets)/[A-Za-z0-9_.-]+\.[a-z]+)", body))):
            if not (skill_dir / ref).exists() and Path(skill_dir / ref) not in self.outputs:
                self.fail("%s: SKILL.md mentions %s, which does not exist" % (rel, ref))
        return meta, body

    # -- step 3: examples --------------------------------------------------------------
    def build_examples(self):
        graphs = {}
        for gname, model_file in MODEL_EXAMPLES.items():
            model = json.loads((EXAMPLES / "models" / model_file).read_text(encoding="utf-8"))
            F, stats = model_audit.audit(model)
            srg = model_audit.build_srg(model, F, stats)
            self.put(EXAMPLES / "graphs" / ("%s.json" % gname), json.dumps(srg, ensure_ascii=False, indent=2) + "\n")
        paths = set((EXAMPLES / "graphs").glob("*.json")) | {p for p in self.outputs if p.parent == EXAMPLES / "graphs"}
        for gpath in sorted(paths):
            raw = self.outputs.get(gpath)
            data = json.loads(raw.decode("utf-8") if raw is not None else gpath.read_text(encoding="utf-8"))
            g = rgraph.SRG(data)
            g.check()
            for i in g.errors:
                self.fail("%s: %s" % (gpath.relative_to(ROOT), i.message))
            for i in g.issues:
                if i.level == "warning":
                    self.fail("%s: example should be warning-free: %s" % (gpath.relative_to(ROOT), i.message))
            graphs[gpath.stem] = g
        for page in sorted(EXAMPLES.glob("*.md")):
            text = page.read_text(encoding="utf-8")
            self.put(page, self.fill_generated(text, graphs, page))
        pages = [ROOT / "README.md"] + sorted(SKILLS.glob("*/paper.md"))
        for page in pages:
            if page.exists():
                self.put(page, self.fill_generated(page.read_text(encoding="utf-8"), graphs, page))
        return graphs

    def fill_generated(self, text, graphs, page):
        def fill(m):
            key = m.group(2)
            kind, _, gname = key.partition("-")
            if kind in ("model", "audit"):
                mpath = EXAMPLES / "models" / ("%s.json" % gname)
                if not mpath.exists():
                    self.fail("%s: no model %s" % (page.relative_to(ROOT), mpath.name))
                    return m.group(0)
                model = json.loads(mpath.read_text(encoding="utf-8"))
                if kind == "model":
                    inner = "```mermaid\n%s```" % model_audit.mermaid(model)
                else:
                    F, stats = model_audit.audit(model)
                    report = model_audit.report(model, F, stats).strip().splitlines()
                    inner = "\n".join(line.replace("# Model audit", "#### Model audit", 1) if line.startswith("# ")
                                      else ("#####" + line[2:] if line.startswith("## ") else line) for line in report)
                return "%s\n%s\n%s" % (m.group(1), inner, m.group(4))
            if kind not in ("mermaid", "outline", "check", "xai") or gname not in graphs:
                self.fail("%s: unknown generated block %r" % (page.relative_to(ROOT), key))
                return m.group(0)
            g = graphs[gname]
            ev = g.evaluate()
            if kind == "xai":
                targets = [n for n in g.order if g.ntype(n) == "conclusion"]
                inner = "\n".join(rgraph.xai_sections(g, targets)).strip()
            elif kind == "mermaid":
                inner = "```mermaid\n%s```" % rgraph.render_mermaid(g, ev)
            elif kind == "outline":
                inner = "```text\n%s\n```" % rgraph.render_outline(g, ev).rstrip("\n")
            else:
                labels = g.grounded_labels()
                rows = ["| conclusion | supported to degree | grounded status |", "|---|---|---|"]
                for nid in g.order:
                    if g.ntype(nid) == "conclusion":
                        rows.append("| %s: %s | %.2f | %s |" % (nid, g.nodes[nid]["text"], ev.values[nid], labels.get(nid)))
                post, _ = g.bayes()
                if post:
                    rows += ["", "| hypothesis | prior | posterior |", "|---|---|---|"]
                    for h, r in post.items():
                        rows.append("| %s: %s | %s | %.3f |" % (h, g.nodes[h]["text"], rgraph.fmt(r["prior"]), r["posterior"]))
                inner = "\n".join(rows)
            return "%s\n%s\n%s" % (m.group(1), inner, m.group(4))

        return GEN_BLOCK.sub(fill, text)

    # -- step 4: portable prompts --------------------------------------------------------
    def build_portable(self, skill_dir, meta, body):
        name = skill_dir.name
        body = SHARED_BLOCK.sub(lambda m: m.group(3).strip(), body).strip()
        preamble = (
            "You follow the \"%s\" method below. Where it mentions references/<file>.md, use the section "
            "with that heading in the attached knowledge file. Files under scripts/ are optional checkers "
            "for assistants that can run Python; without them, apply the same checks by hand.\n\n" % name)
        instructions = preamble + body + "\n"
        n = len(instructions)
        if n > INSTRUCTION_LIMIT:
            self.fail("portable/%s/instructions.md is %d characters; keep it within %d" % (name, n, INSTRUCTION_LIMIT))
        self.notes.append("%-28s instructions %5d chars" % (name, n))
        self.put(PORTABLE / name / "instructions.md", instructions)
        parts = ["# Knowledge file for %s\n" % name,
                 "Reference material for the %s instructions, from %s. Each section below is one file of the "
                 "skill.\n" % (name, REPO_URL)]
        refs = {}
        ref_dir = skill_dir / "references"
        if ref_dir.exists():
            for ref in ref_dir.glob("*.md"):
                refs[ref.name] = ref.read_bytes()
        for path, data in self.outputs.items():
            if path.parent == ref_dir and path.suffix == ".md":
                refs[path.name] = data
        for fname in sorted(refs):
            content = refs[fname].decode("utf-8").strip()
            parts.append("\n---\n\n# File: references/%s\n\n%s\n" % (fname, content))
        self.put(PORTABLE / name / "knowledge.md", "".join(parts))

    # -- step 5: zips -----------------------------------------------------------------
    def build_zip(self, skill_dir):
        name = skill_dir.name
        files = {}
        for p in sorted(skill_dir.rglob("*")):
            if p.is_dir() or "__pycache__" in p.parts or p.suffix == ".pyc" or p.name == ".DS_Store":
                continue
            rel = p.relative_to(skill_dir)
            if rel.parts[0] == "evals":
                continue
            files[str(Path(name) / rel)] = self.outputs.get(p, p.read_bytes())
        for p, data in self.outputs.items():
            try:
                rel = p.relative_to(skill_dir)
            except ValueError:
                continue
            files[str(Path(name) / rel)] = data
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
            for arc in sorted(files):
                info = zipfile.ZipInfo(arc.replace("\\", "/"), date_time=ZIP_DATE)
                info.external_attr = 0o100644 << 16
                info.create_system = 3
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, files[arc])
        self.put(DIST / ("%s.zip" % name), buf.getvalue())

    # -- step 6: marketplace ------------------------------------------------------------
    def build_marketplace(self, metas):
        names = [n for n in PLUGIN_ORDER if n in metas] + sorted(set(metas) - set(PLUGIN_ORDER))
        plugins = [{
            "name": "semantic-reasoning-suite",
            "description": "All semantic reasoning skills: the core method plus legal, public-law, administrative-law, "
                           "medical, financial, Islamic finance, proof, game and workflow audit, code audit and OSINT "
                           "reasoning; audits of tokenized real-world assets, stablecoins, wallets, tokenomics and "
                           "Islamic smart contracts; and management skills for hospitals, universities, start-ups and "
                           "bank personnel, SWOT and persona analysis, and selecting educational AI agents.",
            "source": "./",
            "strict": False,
            "skills": ["./skills/%s" % n for n in names],
        }]
        for n in names:
            desc = str(metas[n]["description"]).split(". ")[0].rstrip(".") + "."
            plugins.append({"name": n, "description": desc, "source": "./", "strict": False, "skills": ["./skills/%s" % n]})
        market = {
            "name": "semantic-reasoning-skills",
            "owner": {"name": AUTHOR},
            "metadata": {"description": "Agent Skills for rigorous, explainable reasoning shown as semantic graphs",
                         "version": "1.2.0"},
            "plugins": plugins,
        }
        self.put(ROOT / ".claude-plugin" / "marketplace.json", json.dumps(market, ensure_ascii=False, indent=2) + "\n")

    # -- run -------------------------------------------------------------------------
    def run(self):
        skill_dirs = sorted(p.parent for p in SKILLS.glob("*/SKILL.md"))
        metas = {}
        bodies = {}
        for sd in skill_dirs:
            text = self.sync_skill(sd)
            meta, body = self.validate_skill(sd, text)
            if meta:
                metas[sd.name] = meta
                bodies[sd.name] = body
        self.build_examples()
        for sd in skill_dirs:
            if sd.name in metas:
                self.build_portable(sd, metas[sd.name], bodies[sd.name])
        for sd in skill_dirs:
            self.build_zip(sd)
        self.build_marketplace(metas)
        return self.finish()

    def finish(self):
        stale = []
        for path, data in sorted(self.outputs.items()):
            old = path.read_bytes() if path.exists() else None
            if path.suffix == ".zip" and old is not None:
                same = zip_contents(old) == zip_contents(data)
            else:
                same = old == data
            if same:
                continue
            if self.check_only:
                stale.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
        for n in self.notes:
            print(n)
        for p in self.problems:
            print("PROBLEM: " + p)
        if stale:
            print("STALE (run python tools/build.py): " + ", ".join(stale))
        ok = not self.problems and not stale
        print("build %s: %d skills, %d generated files" % ("OK" if ok else "FAILED",
                                                          len(list(SKILLS.glob('*/SKILL.md'))), len(self.outputs)))
        return 0 if ok else 1


def zip_contents(data):
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        return sorted((i.filename, zf.read(i.filename)) for i in zf.infolist())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if generated files are out of date")
    a = ap.parse_args()
    return Build(a.check).run()


if __name__ == "__main__":
    sys.exit(main())
