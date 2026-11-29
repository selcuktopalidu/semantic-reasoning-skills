"""Tests for the shared-file groups of tools/build.py."""
import importlib.util
import os
import unittest
from pathlib import Path

ROOT = Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_spec = importlib.util.spec_from_file_location("build", ROOT / "tools" / "build.py")
build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build)


class Groups(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        b = build.Build(check_only=True)
        for sd in sorted(p.parent for p in build.SKILLS.glob("*/SKILL.md")):
            b.sync_skill(sd)
        cls.files = {str(p.relative_to(ROOT)).replace(os.sep, "/") for p in b.outputs}

    def has(self, skill, rel):
        return "skills/%s/%s" % (skill, rel) in self.files

    def test_every_skill_gets_the_shared_core(self):
        for sd in build.SKILLS.glob("*/SKILL.md"):
            name = sd.parent.name
            for rel in ("scripts/rgraph.py", "assets/srg.schema.json", "references/graph-spec.md"):
                self.assertTrue(self.has(name, rel), "%s lacks %s" % (name, rel))

    def test_group_references_reach_members_only(self):
        for group, members in build.GROUPS.items():
            refs = [p.name for p in (build.SHARED / ("references-" + group)).glob("*.md")]
            self.assertTrue(refs, "group %s has no reference files" % group)
            for sd in build.SKILLS.glob("*/SKILL.md"):
                name = sd.parent.name
                for ref in refs:
                    self.assertEqual(self.has(name, "references/" + ref), name in members, (group, name, ref))

    def test_model_checker_reaches_the_audit_skills_only(self):
        for sd in build.SKILLS.glob("*/SKILL.md"):
            name = sd.parent.name
            self.assertEqual(self.has(name, "scripts/model_audit.py"), name in build.MODEL_AUDIT_SKILLS, name)

    def test_every_skill_is_in_the_plugin_order(self):
        names = {p.parent.name for p in build.SKILLS.glob("*/SKILL.md")}
        self.assertEqual(names, set(build.PLUGIN_ORDER))


if __name__ == "__main__":
    unittest.main()
