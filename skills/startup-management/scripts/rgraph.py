#!/usr/bin/env python3
"""
rgraph.py - toolkit for Semantic Reasoning Graphs (SRG v1).

An SRG is a typed graph of an argument: facts, evidence, rules, definitions,
assumptions, inference steps, objections and conclusions, annotated with fuzzy
truth degrees (vagueness) and probabilities (uncertainty). This script

  * validates a graph (structure, types, ranges, circular reasoning),
  * evaluates it (fuzzy argument strength with a chosen t-norm/t-conorm,
    Dung-style grounded labels, Bayesian posteriors, sensitivity),
  * checks reasoning hygiene (over-claiming, unsupported conclusions,
    contradictions accepted together, confounders, colliders, mediators,
    evidence that is not independent),
  * explains it (XAI): why each step is warranted, how much each premise contributed
    (Shapley attribution), why this conclusion rather than its rival (contrastive), and the
    smallest change that would flip it (counterfactual),
  * renders it (Mermaid, Graphviz DOT, text outline, GraphML, RDF Turtle),
  * drafts a plain-language walk-through of how and why the conclusion was reached.

Only the Python 3.8+ standard library is needed.

Commands
  validate FILE                structural checks only (exit code 1 on errors)
  check FILE                   validate + evaluate + reasoning warnings
  evaluate FILE [--write OUT]  value of every node (add --json for JSON)
  render FILE --format F       F = mermaid | dot | outline | graphml | turtle
  explain FILE                 Markdown walk-through scaffold (includes the XAI sections)
  xai FILE [--target ID]       attribution, contrastive and counterfactual explanations
  template                     print a starter graph

FILE may be a .json file, '-' for stdin, or a Markdown file containing a
fenced json block with the graph.

Semantics (see references/graph-spec.md for the full description)
  base(n)      = confidence(n) * truth(n)      (missing values count as 1)
  inference I  = T(T(premises), strength) AND NOT S(undercutters)
  claim C      = S(supporting inferences / supports) AND NOT S(attackers)
  NOT x        = 1 - x;  T = t-norm (default min), S = t-conorm (default max)
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import defaultdict, deque
from xml.sax.saxutils import escape as xml_escape
from xml.sax.saxutils import quoteattr

SRG_VERSION = "1.0"
NS = "https://github.com/selcuktopalidu/semantic-reasoning-skills/srg#"

NODE_TYPES = {
    "question": "what is being asked",
    "fact": "accepted or given state of affairs",
    "evidence": "observation, test result, document or data item whose weight is assessed",
    "definition": "meaning of a term, including membership functions for vague terms",
    "rule": "general rule, norm, law, theorem, principle or standard",
    "assumption": "taken as true without support",
    "hypothesis": "candidate explanation or answer under evaluation",
    "claim": "intermediate proposition",
    "inference": "a reasoning step, with method and strength",
    "objection": "counterargument, defence, exception, rebuttal or rival explanation",
    "conclusion": "final answer",
    "gap": "missing information that matters",
    "entity": "thing in the world: person, organisation, contract, drug, function, state",
    "action": "recommended next step, fix, test or remedy",
    "source": "document, dataset, witness or outlet",
}
PROPOSITIONAL = {"fact", "evidence", "definition", "rule", "assumption",
                 "hypothesis", "claim", "objection", "conclusion"}
EVALUATED = PROPOSITIONAL | {"inference"}
LEAF_TYPES = {"fact", "evidence", "definition", "rule", "assumption"}

EDGE_TYPES = {
    "premise": "X is a premise of inference I",
    "concludes": "inference I concludes X",
    "supports": "X supports Y directly (shorthand for a one-premise inference)",
    "attacks": "X attacks claim or premise Y (rebut / undermine)",
    "undercuts": "X attacks the inference step Y itself (exception, broken warrant)",
    "implies": "logical implication between propositions",
    "contradicts": "the two propositions cannot both hold",
    "equivalent": "logically equivalent propositions",
    "instance_of": "X is an instance of the general Y",
    "causes": "X causally influences Y (sign '+' or '-')",
    "correlates": "X and Y are associated; no causal claim",
    "evidence_for": "X raises the probability of Y (lr > 1 or likelihood)",
    "evidence_against": "X lowers the probability of Y (lr < 1 or likelihood)",
    "derived_from": "X was derived, copied or reported from Y (provenance)",
    "depends_on": "X depends on Y (lemma, module, task)",
    "part_of": "X is part of Y",
    "precedes": "X happens before Y",
    "relates": "generic semantic relation; put the predicate in 'label'",
    "answers": "conclusion X answers question Y",
}
SUPPORT_EDGES = {"premise", "concludes", "supports"}
ATTACK_EDGES = {"attacks", "undercuts"}
EVIDENCE_EDGES = {"evidence_for", "evidence_against"}
STATUSES = {"given", "derived", "assumed", "contested", "rejected", "unverified", "open"}
ID_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,63}$")
MERMAID_RESERVED = {"end", "graph", "flowchart", "subgraph", "style", "class",
                    "classdef", "click", "linkstyle", "direction", "default", "call", "href"}

METHOD_ABBREV = {
    "deduction.modus_ponens": "MP", "deduction.modus_tollens": "MT",
    "deduction.hypothetical_syllogism": "HS", "deduction.disjunctive_syllogism": "DS",
    "deduction.syllogism": "Syl", "deduction.universal_instantiation": "∀E",
    "deduction.case_analysis": "Cases", "deduction.reductio": "RAA",
    "deduction.contraposition": "CP", "deduction.induction": "Ind",
    "deduction.algebra": "Alg", "deduction.computation": "Calc",
    "deduction.definition": "Def", "deduction.subsumption": "Sub",
    "deduction.model_checking": "MC",
    "defeasible.default": "DMP", "defeasible.analogy": "Ana",
    "defeasible.precedent": "Prec", "defeasible.presumption": "Pres",
    "defeasible.testimony": "Auth",
    "ampliative.induction": "Gen", "ampliative.abduction": "IBE",
    "ampliative.statistical": "Stat", "ampliative.bayesian": "Bayes",
    "causal.intervention": "do()", "causal.counterfactual": "CF",
    "causal.mechanism": "Mech",
    "fuzzy.rule": "FR", "fuzzy.aggregation": "Agg",
    "decision.mcdm": "MCDM", "decision.expected_utility": "EU",
}


# ----------------------------------------------------------------------------
# fuzzy operators
# ----------------------------------------------------------------------------

TNORMS = {
    "min": lambda a, b: min(a, b),
    "product": lambda a, b: a * b,
    "lukasiewicz": lambda a, b: max(0.0, a + b - 1.0),
}
TCONORMS = {
    "max": lambda a, b: max(a, b),
    "probsum": lambda a, b: a + b - a * b,
    "bounded": lambda a, b: min(1.0, a + b),
}


def fold(op, xs, unit):
    acc = unit
    for x in xs:
        acc = op(acc, x)
    return acc


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def fmt(x):
    return "—" if x is None else ("%.2f" % x)


# ----------------------------------------------------------------------------
# issues
# ----------------------------------------------------------------------------

class Issue:
    __slots__ = ("level", "code", "message")

    def __init__(self, level, code, message):
        self.level, self.code, self.message = level, code, message

    def as_dict(self):
        return {"level": self.level, "code": self.code, "message": self.message}

    def __str__(self):
        return "%-7s %s: %s" % (self.level.upper(), self.code, self.message)


# ----------------------------------------------------------------------------
# evaluation result
# ----------------------------------------------------------------------------

class Evaluation:
    def __init__(self, values, base, cyclic, converged, iterations, tnorm, tconorm):
        self.values = values
        self.base = base
        self.cyclic = cyclic
        self.converged = converged
        self.iterations = iterations
        self.tnorm = tnorm
        self.tconorm = tconorm


# ----------------------------------------------------------------------------
# graph
# ----------------------------------------------------------------------------

class SRG:
    def __init__(self, data):
        self.issues = []
        if not isinstance(data, dict):
            raise ValueError("the graph must be a JSON object with 'nodes' and 'edges'")
        self.data = data
        self.nodes = {}
        self.order = []
        self.edges = []
        self.sources = {}
        self._validated = False
        self._supported = None
        self._index()

    # -- issue helpers -------------------------------------------------------
    def err(self, code, msg):
        self.issues.append(Issue("error", code, msg))

    def warn(self, code, msg):
        self.issues.append(Issue("warning", code, msg))

    def info(self, code, msg):
        self.issues.append(Issue("info", code, msg))

    @property
    def errors(self):
        return [i for i in self.issues if i.level == "error"]

    # -- indexing --------------------------------------------------------------
    def _index(self):
        nodes = self.data.get("nodes")
        edges = self.data.get("edges", [])
        if not isinstance(nodes, list) or not nodes:
            self.err("no-nodes", "'nodes' must be a non-empty list")
            nodes = []
        if not isinstance(edges, list):
            self.err("edges-not-list", "'edges' must be a list")
            edges = []
        for i, n in enumerate(nodes):
            if not isinstance(n, dict):
                self.err("node-not-object", "nodes[%d] is not an object" % i)
                continue
            nid = n.get("id")
            if not isinstance(nid, str) or not ID_RE.match(nid):
                self.err("node-id", "nodes[%d] has an invalid id %r (start with a letter; letters, "
                                    "digits and underscore only; at most 64 characters)" % (i, nid))
                continue
            if nid in self.nodes:
                self.err("duplicate-id", "duplicate node id %s" % nid)
                continue
            self.nodes[nid] = n
            self.order.append(nid)
        for j, e in enumerate(edges):
            if not isinstance(e, dict):
                self.err("edge-not-object", "edges[%d] is not an object" % j)
                continue
            d = dict(e)
            d["_i"] = j
            self.edges.append(d)
        srcs = self.data.get("sources", [])
        if isinstance(srcs, list):
            for s in srcs:
                if isinstance(s, dict) and isinstance(s.get("id"), str):
                    self.sources[s["id"]] = s

    def ntype(self, nid):
        n = self.nodes.get(nid)
        return n.get("type") if n else None

    def valid_edges(self):
        for e in self.edges:
            if e.get("from") in self.nodes and e.get("to") in self.nodes and e.get("type") in EDGE_TYPES:
                yield e

    def base_value(self, nid):
        n = self.nodes[nid]
        t, c = n.get("truth"), n.get("confidence")
        t = t if is_num(t) else None
        c = c if is_num(c) else None
        if t is None and c is None:
            return 0.0 if n.get("status") == "rejected" else 1.0
        if t is None:
            return float(c)
        if c is None:
            return float(t)
        return float(t) * float(c)

    # -- validation --------------------------------------------------------------
    def validate(self):
        if self._validated:
            return self.issues
        self._validated = True
        ver = self.data.get("srg")
        if ver is None:
            self.info("version", "no 'srg' version field; assuming %s" % SRG_VERSION)
        elif str(ver).split(".")[0] != SRG_VERSION.split(".")[0]:
            self.warn("version", "graph declares srg %s; this tool implements %s" % (ver, SRG_VERSION))

        for nid in self.order:
            n = self.nodes[nid]
            t = n.get("type")
            if t not in NODE_TYPES:
                self.err("node-type", "%s: unknown type %r (use one of: %s)" % (nid, t, ", ".join(NODE_TYPES)))
            if not isinstance(n.get("text"), str) or not n["text"].strip():
                self.err("node-text", "%s: 'text' is required" % nid)
            for k in ("truth", "confidence", "strength", "prior"):
                if k in n and n[k] is not None and not (is_num(n[k]) and 0.0 <= n[k] <= 1.0):
                    self.err("range", "%s: '%s' must be a number in [0, 1]" % (nid, k))
            if "status" in n and n["status"] not in STATUSES:
                self.warn("status", "%s: unknown status %r (expected: %s)" % (nid, n["status"], ", ".join(sorted(STATUSES))))
            src = n.get("source")
            if src is not None and self.sources:
                for s in (src if isinstance(src, list) else [src]):
                    if s not in self.sources:
                        self.warn("unknown-source", "%s: source %r is not listed in 'sources'" % (nid, s))
            if t == "inference":
                m = n.get("method")
                if not str(n.get("why", "")).strip():
                    self.warn("why-missing", "%s: say why this step is warranted ('why': why this rule or method "
                                             "applies here) — the explanation needs it" % nid)
                if not m:
                    self.warn("method-missing", "%s: inference step without 'method'" % nid)
                elif not str(m).startswith("deduction."):
                    if "strength" not in n:
                        self.warn("strength-missing", "%s: non-deductive step (%s) has no 'strength'; 1.0 is "
                                                      "assumed — state how reliable this step is" % (nid, m))
                    elif n.get("strength") == 1:
                        self.warn("strength-overclaim", "%s: a %s step with strength 1.0 claims certainty that "
                                                        "non-deductive inference rarely has" % (nid, m))
            if t == "assumption":
                self.info("assumption", "%s is an assumption; keep it visible in the answer" % nid)
            if t == "rule" and n.get("status") == "unverified":
                self.info("unverified-rule", "%s: rule marked unverified — say so in the answer" % nid)

        premises = defaultdict(list)
        conclusions = defaultdict(list)
        touched = set()
        for e in self.edges:
            j = e["_i"]
            f, to, ty = e.get("from"), e.get("to"), e.get("type")
            if ty not in EDGE_TYPES:
                self.err("edge-type", "edges[%d]: unknown type %r (use one of: %s)" % (j, ty, ", ".join(EDGE_TYPES)))
                continue
            missing = [x for x in (f, to) if x not in self.nodes]
            if missing:
                self.err("dangling-edge", "edges[%d] (%s → %s, %s) refers to missing node(s) %s"
                         % (j, f, to, ty, ", ".join(map(str, missing))))
                continue
            if f == to and ty not in ("relates",):
                self.err("self-loop", "edges[%d]: %s %s itself" % (j, f, ty))
            touched.update((f, to))
            w = e.get("weight")
            if w is not None and not (is_num(w) and 0.0 <= w <= 1.0):
                self.err("range", "edges[%d]: 'weight' must be a number in [0, 1]" % j)
            lr = e.get("lr")
            if lr is not None and not (is_num(lr) and lr > 0):
                self.err("range", "edges[%d]: 'lr' must be a positive number" % j)
            lk = e.get("likelihood")
            if lk is not None and not (is_num(lk) and 0.0 < lk <= 1.0):
                self.err("range", "edges[%d]: 'likelihood' must be in (0, 1]" % j)
            tf, tt = self.ntype(f), self.ntype(to)
            if ty == "premise":
                if tt != "inference":
                    self.err("premise-target", "edges[%d]: 'premise' must point into an inference node (%s is %s)" % (j, to, tt))
                else:
                    premises[to].append(f)
                if tf not in PROPOSITIONAL:
                    self.warn("premise-source", "edges[%d]: premise %s is a %s, not a proposition" % (j, f, tf))
            elif ty == "concludes":
                if tf != "inference":
                    self.err("concludes-source", "edges[%d]: 'concludes' must start at an inference node (%s is %s)" % (j, f, tf))
                else:
                    conclusions[f].append(to)
                if tt not in PROPOSITIONAL:
                    self.err("concludes-target", "edges[%d]: an inference can only conclude a proposition (%s is %s)" % (j, to, tt))
            elif ty == "undercuts":
                if tt != "inference":
                    self.err("undercut-target", "edges[%d]: 'undercuts' must target an inference node (%s is %s); "
                                                "use 'attacks' for claims and premises" % (j, to, tt))
            elif ty == "attacks":
                if tt == "inference":
                    self.err("attack-target", "edges[%d]: to attack the step %s itself use 'undercuts'" % (j, to))
                elif tt not in PROPOSITIONAL:
                    self.warn("attack-target", "edges[%d]: %s is a %s; attacks are meant for propositions" % (j, to, tt))
            elif ty == "supports":
                if tf not in PROPOSITIONAL or tt not in PROPOSITIONAL:
                    self.warn("supports-endpoints", "edges[%d]: 'supports' should link two propositions (%s → %s)" % (j, tf, tt))
            elif ty in EVIDENCE_EDGES:
                if lr is not None:
                    if ty == "evidence_for" and lr < 1:
                        self.warn("lr-direction", "edges[%d]: evidence_for with lr %.3g < 1 lowers the probability" % (j, lr))
                    if ty == "evidence_against" and lr > 1:
                        self.warn("lr-direction", "edges[%d]: evidence_against with lr %.3g > 1 raises the probability" % (j, lr))
            elif ty == "causes":
                sign = e.get("sign", "+")
                if sign not in ("+", "-"):
                    self.err("causal-sign", "edges[%d]: 'sign' must be '+' or '-'" % j)
            elif ty == "answers":
                if tt != "question":
                    self.warn("answers-target", "edges[%d]: 'answers' should point to a question node" % j)

        for nid in self.order:
            if self.ntype(nid) == "inference":
                if not premises.get(nid):
                    self.err("inference-no-premise", "%s: inference step has no premise edges" % nid)
                if not conclusions.get(nid):
                    self.err("inference-no-conclusion", "%s: inference step concludes nothing" % nid)
                elif len(conclusions[nid]) > 1:
                    self.warn("inference-many-conclusions", "%s concludes %d propositions; one conclusion per step "
                                                            "keeps the graph checkable" % (nid, len(conclusions[nid])))
        for nid in self.order:
            if nid not in touched and self.ntype(nid) != "question":
                self.warn("isolated", "%s is not connected to anything" % nid)

        cycle = self.support_cycle()
        if cycle:
            self.err("circular-reasoning", "support cycle: %s" % " → ".join(cycle))

        # unsupported conclusions
        incoming = defaultdict(int)
        for e in self.valid_edges():
            if e["type"] in ("concludes", "supports") or (e["type"] in EVIDENCE_EDGES):
                incoming[e["to"]] += 1
        for nid in self.order:
            if self.ntype(nid) == "conclusion" and not incoming[nid]:
                self.warn("unsupported-conclusion", "%s: conclusion has no supporting inference, support or evidence" % nid)
            if self.ntype(nid) == "claim" and not incoming[nid] and self.nodes[nid].get("status") != "assumed":
                self.warn("unsupported-claim", "%s: intermediate claim has no support; it behaves like an assumption" % nid)
        if not any(self.ntype(n) == "conclusion" for n in self.order):
            self.info("no-conclusion", "the graph has no node of type 'conclusion'")
        return self.issues

    def support_cycle(self):
        adj = defaultdict(list)
        for e in self.valid_edges():
            if e["type"] in SUPPORT_EDGES:
                adj[e["from"]].append(e["to"])
        color = {}
        parent = {}
        for start in self.order:
            if color.get(start):
                continue
            stack = [(start, iter(adj[start]))]
            color[start] = 1
            while stack:
                node, it = stack[-1]
                nxt = next(it, None)
                if nxt is None:
                    color[node] = 2
                    stack.pop()
                    continue
                c = color.get(nxt, 0)
                if c == 0:
                    color[nxt] = 1
                    parent[nxt] = node
                    stack.append((nxt, iter(adj[nxt])))
                elif c == 1:
                    path = [nxt]
                    cur = node
                    while cur != nxt:
                        path.append(cur)
                        cur = parent[cur]
                    path.append(nxt)
                    return list(reversed(path))
        return None

    # -- evaluation ----------------------------------------------------------------
    def _incidence(self, ignore_edges=()):
        prem, concl, sup, att, und = (defaultdict(list) for _ in range(5))
        for e in self.valid_edges():
            if e["_i"] in ignore_edges:
                continue
            f, t, ty = e["from"], e["to"], e["type"]
            w = e.get("weight", 1.0)
            w = float(w) if is_num(w) else 1.0
            if ty == "premise":
                prem[t].append(f)
            elif ty == "concludes":
                concl[t].append(f)
            elif ty == "supports":
                sup[t].append((f, w))
            elif ty == "attacks":
                att[t].append((f, w))
            elif ty == "undercuts":
                und[t].append((f, w))
        return prem, concl, sup, att, und

    def evaluate(self, tnorm="min", tconorm="max", overrides=None, ignore_edges=()):
        T, S = TNORMS[tnorm], TCONORMS[tconorm]
        prem, concl, sup, att, und = self._incidence(ignore_edges)
        ev = [n for n in self.order if self.ntype(n) in EVALUATED]
        base = {n: self.base_value(n) for n in self.order}
        # a hypothesis without explicit truth/confidence enters the argument with its posterior
        for h, r in self.bayes(overrides)[0].items():
            nh = self.nodes[h]
            if not is_num(nh.get("truth")) and not is_num(nh.get("confidence")):
                base[h] = r["posterior"]
        if overrides:
            base.update(overrides)

        def g(x, val):
            return val[x] if x in val else 1.0

        def update(nid, val):
            if self.ntype(nid) == "inference":
                c = fold(T, [g(p, val) for p in prem[nid]], 1.0)
                s = self.nodes[nid].get("strength", 1.0)
                s = float(s) if is_num(s) else 1.0
                u = fold(S, [T(g(x, val), w) for x, w in und[nid]], 0.0)
                return T(T(c, s), 1.0 - u)
            terms = [g(i, val) for i in concl[nid]] + [T(g(x, val), w) for x, w in sup[nid]]
            s_ = fold(S, terms, 0.0) if terms else base[nid]
            a = fold(S, [T(g(x, val), w) for x, w in att[nid]], 0.0)
            return T(s_, 1.0 - a)

        deps = defaultdict(set)
        for t, lst in prem.items():
            deps[t].update(lst)
        for t, lst in concl.items():
            deps[t].update(lst)
        for d in (sup, att, und):
            for t, lst in d.items():
                deps[t].update(f for f, _ in lst)
        order, cyclic = topo_sort(ev, deps)
        if not cyclic:
            val = {}
            for nid in order:
                val[nid] = update(nid, val)
            return Evaluation(val, base, [], True, 1, tnorm, tconorm)
        val = {n: (1.0 if self.ntype(n) == "inference" else base[n]) for n in ev}
        converged, it = False, 0
        for it in range(1, 2001):
            new = {n: 0.5 * val[n] + 0.5 * update(n, val) for n in ev}
            delta = max(abs(new[k] - val[k]) for k in ev) if ev else 0.0
            val = new
            if delta < 1e-10:
                converged = True
                break
        return Evaluation(val, base, cyclic, converged, it, tnorm, tconorm)

    def has_support(self):
        if self._supported is None:
            s = set()
            for e in self.valid_edges():
                if e["type"] in ("concludes", "supports", "premise"):
                    s.add(e["to"])
            self._supported = s
        return self._supported

    def leaves(self):
        sup = self.has_support()
        return [n for n in self.order if self.ntype(n) in PROPOSITIONAL and n not in sup]

    def grounded_labels(self):
        """Crisp structured labelling (least fixed point, in the spirit of grounded semantics).

        leaf proposition : IN if every attacker is OUT; OUT if some attacker is IN
        inference step   : IN if all premises are IN and every undercutter is OUT;
                           OUT if a premise is OUT or an undercutter is IN
        derived claim    : IN if some supporter is IN and every attacker is OUT;
                           OUT if some attacker is IN or every supporter is OUT
        Weights and degrees are ignored; whatever stays open is UNDEC.
        Nodes with status 'rejected' are OUT from the start.
        """
        prem, concl, sup, att, und = self._incidence()
        attackers = defaultdict(list)
        for t, lst in att.items():
            attackers[t].extend(f for f, _ in lst)
        undercutters = {t: [f for f, _ in lst] for t, lst in und.items()}
        supporters = defaultdict(list)
        for t, lst in concl.items():
            supporters[t].extend(lst)
        for t, lst in sup.items():
            supporters[t].extend(f for f, _ in lst)
        nodes = [n for n in self.order if self.ntype(n) in EVALUATED]
        label = {n: "OUT" for n in nodes if self.nodes[n].get("status") == "rejected"}

        def lab(x):
            return label.get(x) if x in self.nodes and self.ntype(x) in EVALUATED else "IN"

        changed = True
        while changed:
            changed = False
            for x in nodes:
                if x in label:
                    continue
                new = None
                if self.ntype(x) == "inference":
                    ps, us = prem[x], undercutters.get(x, [])
                    if any(lab(p) == "OUT" for p in ps) or any(lab(u) == "IN" for u in us):
                        new = "OUT"
                    elif all(lab(p) == "IN" for p in ps) and all(lab(u) == "OUT" for u in us):
                        new = "IN"
                else:
                    atts, sups = attackers[x], supporters[x]
                    if any(lab(a) == "IN" for a in atts):
                        new = "OUT"
                    elif sups and all(lab(s) == "OUT" for s in sups):
                        new = "OUT"
                    elif all(lab(a) == "OUT" for a in atts) and (not sups or any(lab(s) == "IN" for s in sups)):
                        new = "IN"
                if new:
                    label[x] = new
                    changed = True
        for x in nodes:
            label.setdefault(x, "UNDEC")
        return label

    def bayes(self, overrides=None):
        """Posterior probabilities for hypothesis nodes.

        Group mode: hypotheses sharing 'group' are mutually exclusive and exhaustive;
        evidence edges carry 'likelihood' = P(E | H) for every hypothesis of the group.
        Binary mode: a hypothesis with 'prior' and evidence edges carrying 'lr'.
        Evidence whose node has confidence c < 1 is discounted: L -> L ** c
        (a heuristic that shrinks the evidence toward "no information").
        'overrides' may replace an evidence node's confidence (used by sensitivity).
        """
        overrides = overrides or {}
        results, notes = {}, []
        groups = defaultdict(list)
        for nid in self.order:
            n = self.nodes[nid]
            if self.ntype(nid) == "hypothesis" and n.get("group") is not None:
                groups[str(n["group"])].append(nid)

        def disc(src):
            if src in overrides:
                return float(overrides[src])
            c = self.nodes[src].get("confidence")
            return float(c) if is_num(c) else 1.0

        for gname, hyps in groups.items():
            priors = {h: self.nodes[h].get("prior") for h in hyps}
            if any(not is_num(p) for p in priors.values()):
                notes.append("group %s: every hypothesis needs a 'prior'" % gname)
                continue
            tot = sum(priors.values())
            if abs(tot - 1.0) > 0.01:
                notes.append("group %s: priors sum to %.3f, not 1 — hypotheses must be mutually exclusive and "
                             "exhaustive (normalised here)" % (gname, tot))
            lik = defaultdict(dict)
            for e in self.valid_edges():
                if e["type"] in EVIDENCE_EDGES and e["to"] in hyps and is_num(e.get("likelihood")):
                    lik[e["from"]][e["to"]] = float(e["likelihood"])
            usable = {k: v for k, v in lik.items() if set(v) == set(hyps)}
            for k in sorted(set(lik) - set(usable)):
                notes.append("group %s: evidence %s skipped — give its likelihood under every hypothesis (%s)"
                             % (gname, k, ", ".join(hyps)))
            post = {}
            for h in hyps:
                p = float(priors[h])
                for ev_id, row in usable.items():
                    p *= row[h] ** disc(ev_id)
                post[h] = p
            z = sum(post.values())
            if z <= 0:
                notes.append("group %s: all posteriors are zero" % gname)
                continue
            for h in hyps:
                results[h] = {"prior": float(priors[h]) / tot if tot else None, "posterior": post[h] / z,
                              "evidence": sorted(usable), "mode": "group:" + gname}
            if len(usable) >= 2:
                notes.append("group %s: assumes the %d evidence items are conditionally independent given each "
                             "hypothesis" % (gname, len(usable)))

        grouped = {h for hs in groups.values() for h in hs}
        for nid in self.order:
            n = self.nodes[nid]
            if nid in grouped or not is_num(n.get("prior")):
                continue
            lrs = [(e["from"], float(e["lr"])) for e in self.valid_edges()
                   if e["to"] == nid and e["type"] in EVIDENCE_EDGES and is_num(e.get("lr"))]
            prior = float(n["prior"])
            if prior <= 0.0 or prior >= 1.0:
                results[nid] = {"prior": prior, "posterior": prior, "evidence": [l[0] for l in lrs], "mode": "lr"}
                if lrs:
                    notes.append("%s: a prior of 0 or 1 cannot be moved by evidence" % nid)
                continue
            odds = prior / (1.0 - prior)
            for src, lr in lrs:
                odds *= lr ** disc(src)
            results[nid] = {"prior": prior, "posterior": odds / (1.0 + odds), "evidence": [l[0] for l in lrs], "mode": "lr"}
            if len(lrs) >= 2:
                notes.append("%s: multiplying %d likelihood ratios assumes the findings are conditionally independent; "
                             "correlated findings overstate certainty" % (nid, len(lrs)))
        return results, notes

    def sensitivity(self, targets, tnorm="min", tconorm="max"):
        base_eval = self.evaluate(tnorm, tconorm)
        out = {}
        leaves = self.leaves()
        lows = {l: self.evaluate(tnorm, tconorm, overrides={l: 0.0}).values for l in leaves}
        highs = {l: self.evaluate(tnorm, tconorm, overrides={l: 1.0}).values for l in leaves}
        for t in targets:
            rows = []
            b = base_eval.values.get(t)
            for l in leaves:
                lo, hi = lows[l].get(t), highs[l].get(t)
                if lo is None or hi is None or abs(hi - lo) < 1e-9:
                    continue
                rows.append({"leaf": l, "if_false": lo, "if_true": hi, "baseline": b,
                             "critical": b is not None and b >= 0.5 > lo})
            rows.sort(key=lambda r: -(r["if_true"] - r["if_false"]))
            out[t] = rows
        return out

    # -- explainability (XAI) -------------------------------------------------------
    def players(self, include_background=False):
        """Premises whose values are varied by the explanations: propositional leaves, except
        hypotheses whose value is derived from evidence by Bayes (their evidence nodes are varied
        instead) and, unless include_background is set, rules and definitions held as certain
        background knowledge (no truth or confidence below 1). Uncertain rules are varied."""
        bayes_targets = {e["to"] for e in self.valid_edges() if e["type"] in EVIDENCE_EDGES
                         and (is_num(e.get("lr")) or is_num(e.get("likelihood")))}
        out = []
        for n in self.leaves():
            if n in bayes_targets:
                continue
            if not include_background and self.ntype(n) in ("rule", "definition") and self.base_value(n) >= 1.0:
                continue
            out.append(n)
        return out

    def actual_values(self, players):
        ev = self.evaluate()
        out = {}
        for p in players:
            n = self.nodes[p]
            if self.ntype(p) == "evidence" and any(e["from"] == p and e["type"] in EVIDENCE_EDGES for e in self.valid_edges()):
                c = n.get("confidence")
                out[p] = float(c) if is_num(c) else 1.0
            else:
                out[p] = ev.base[p]
        return out

    def attribution(self, target, tnorm="min", tconorm="max", reference=0.0, max_exact=10, permutations=400):
        """Shapley contribution of each premise to the value of `target`.

        The value of a coalition S is the target's value when the premises in S keep their actual
        values and all other premises are set to `reference` (0 = not established). Contributions
        sum to v(all) - v(none). Exact for up to `max_exact` premises, otherwise estimated from
        a fixed set of random permutations (seeded, so results are reproducible)."""
        players = self.players()
        actual = self.actual_values(players)
        cache = {}

        def v(mask):
            if mask not in cache:
                ov = {p: (actual[p] if mask >> i & 1 else reference) for i, p in enumerate(players)}
                cache[mask] = self.evaluate(tnorm, tconorm, overrides=ov).values.get(target, 0.0)
            return cache[mask]

        n = len(players)
        phi = [0.0] * n
        full = (1 << n) - 1
        if n == 0:
            return {"target": target, "players": [], "v_all": v(0), "v_none": v(0), "exact": True}
        if n <= max_exact:
            fact = [math.factorial(k) for k in range(n + 1)]
            for i in range(n):
                bit = 1 << i
                for mask in range(full + 1):
                    if mask & bit:
                        continue
                    s = bin(mask).count("1")
                    w = fact[s] * fact[n - s - 1] / fact[n]
                    phi[i] += w * (v(mask | bit) - v(mask))
            exact = True
        else:
            import random
            rng = random.Random(0)
            idx = list(range(n))
            for _ in range(permutations):
                rng.shuffle(idx)
                mask, prev = 0, v(0)
                for i in idx:
                    mask |= 1 << i
                    cur = v(mask)
                    phi[i] += cur - prev
                    prev = cur
            phi = [x / permutations for x in phi]
            exact = False
        rows = sorted(({"premise": p, "actual": actual[p], "contribution": phi[i]} for i, p in enumerate(players)),
                      key=lambda r: -abs(r["contribution"]))
        return {"target": target, "players": rows, "v_all": v(full), "v_none": v(0), "exact": exact,
                "reference": reference}

    def counterfactuals(self, target, threshold=0.5, tnorm="min", tconorm="max"):
        """For each premise, the value at which `target` would cross `threshold` (all else fixed).
        Values propagate monotonically, so the crossing point is found by bisection."""
        players = self.players()
        actual = self.actual_values(players)
        base_v = self.evaluate(tnorm, tconorm).values.get(target, 0.0)
        accepted = base_v >= threshold
        out = []

        def f(p, x):
            ov = dict(actual)
            ov[p] = x
            return self.evaluate(tnorm, tconorm, overrides=ov).values.get(target, 0.0)

        for p in players:
            a = actual[p]
            lo_v, hi_v = f(p, 0.0), f(p, 1.0)
            if abs(hi_v - lo_v) < 1e-12:
                continue
            increasing = hi_v > lo_v
            if accepted:
                lo, hi = (0.0, a) if increasing else (a, 1.0)
                if (f(p, lo) if increasing else f(p, hi)) >= threshold:
                    continue  # cannot flip by moving this premise alone
            else:
                lo, hi = (a, 1.0) if increasing else (0.0, a)
                if (f(p, hi) if increasing else f(p, lo)) < threshold:
                    continue
            for _ in range(40):
                mid = (lo + hi) / 2.0
                above = f(p, mid) >= threshold
                if increasing == above:
                    hi = mid
                else:
                    lo = mid
            x_star = (lo + hi) / 2.0
            if accepted:
                direction = "below" if increasing else "above"
            else:
                direction = "above" if increasing else "below"
            out.append({"premise": p, "actual": a, "flip_at": x_star, "direction": direction,
                        "change": abs(x_star - a)})
        out.sort(key=lambda r: r["change"])
        return {"target": target, "value": base_v, "threshold": threshold, "accepted": accepted, "premises": out}

    def prior_threshold(self, hyp, threshold=0.5):
        """Binary-mode hypothesis: the prior at which the posterior would equal `threshold`."""
        post, _ = self.bayes()
        r = post.get(hyp)
        if not r or r.get("mode") != "lr" or not (0 < r["prior"] < 1):
            return None
        lam = (r["posterior"] / (1 - r["posterior"])) / (r["prior"] / (1 - r["prior"])) if r["posterior"] < 1 else None
        if not lam:
            return None
        odds = (threshold / (1 - threshold)) / lam
        return odds / (1 + odds)

    def rivals(self, target):
        """Foils for a contrastive explanation: attackers of the target or of steps behind it,
        hypotheses grouped with a hypothesis behind it, and nodes it contradicts."""
        prem, concl, sup, att, und = self._incidence()
        upstream, stack = set(), [target]
        while stack:
            x = stack.pop()
            for y in prem.get(x, []) + concl.get(x, []) + [f for f, _ in sup.get(x, [])]:
                if y not in upstream:
                    upstream.add(y)
                    stack.append(y)
        foils = []
        for x in [target] + sorted(upstream):
            for a, _ in att.get(x, []) + und.get(x, []):
                foils.append(("objection", a, x))
        groups = {self.nodes[h].get("group") for h in upstream | {target} if self.ntype(h) == "hypothesis"}
        groups.discard(None)
        for nid in self.order:
            if self.ntype(nid) == "hypothesis" and self.nodes[nid].get("group") in groups and nid not in upstream | {target}:
                foils.append(("rival hypothesis", nid, None))
        for e in self.valid_edges():
            if e["type"] == "contradicts" and target in (e["from"], e["to"]):
                foils.append(("contradictory", e["to"] if e["from"] == target else e["from"], None))
        return foils, upstream

    def contrast(self, target, tnorm="min", tconorm="max"):
        ev = self.evaluate(tnorm, tconorm)
        post, _ = self.bayes()
        foils, upstream = self.rivals(target)
        lines = []
        tv = ev.values.get(target, 0.0)
        for kind, foil, hit in foils:
            fv = ev.values.get(foil, 0.0)
            if kind == "objection":
                answered = [e["from"] for e in self.valid_edges() if e["to"] == foil and e["type"] in ATTACK_EDGES]
                why = ("it is answered by %s" % ", ".join(answered)) if answered else (
                    "it is rejected" if self.nodes[foil].get("status") == "rejected" else
                    "it is weak (base %.2f) but unanswered" % ev.base.get(foil, 1.0))
                lines.append("%s (%.2f) rather than objection %s (%.2f) against %s: %s." % (target, tv, foil, fv, hit, why))
            elif kind == "rival hypothesis":
                h_t = next((h for h in [target] + sorted(upstream) if self.ntype(h) == "hypothesis" and
                            self.nodes[h].get("group") == self.nodes[foil].get("group")), None)
                if h_t and h_t in post and foil in post:
                    parts = []
                    lik = defaultdict(dict)
                    for e in self.valid_edges():
                        if e["type"] in EVIDENCE_EDGES and is_num(e.get("likelihood")) and e["to"] in (h_t, foil):
                            lik[e["from"]][e["to"]] = float(e["likelihood"])
                    for ev_id, row in sorted(lik.items()):
                        if h_t in row and foil in row and row[foil] > 0:
                            parts.append("%s favours %s by a factor of %.3g" % (ev_id, h_t, row[h_t] / row[foil]))
                    lines.append("%s (posterior %.3f) rather than %s (posterior %.3f): priors %.3f vs %.3f%s." % (
                        h_t, post[h_t]["posterior"], foil, post[foil]["posterior"], post[h_t]["prior"] or 0,
                        post[foil]["prior"] or 0, ("; " + "; ".join(parts)) if parts else ""))
            else:
                lines.append("%s (%.2f) rather than %s (%.2f), which it contradicts." % (target, tv, foil, fv))
        if self.ntype(target) == "hypothesis" and target in post and post[target]["mode"] == "lr":
            r = post[target]
            lines.append("%s versus its negation: prior %.3f, posterior %.3f — %s." % (
                target, r["prior"], r["posterior"],
                "the evidence makes it more likely than not" if r["posterior"] >= 0.5 else
                "even after the evidence its negation remains more probable"))
        return lines

    # -- reasoning checks -----------------------------------------------------------
    def check(self, tnorm="min", tconorm="max"):
        self.validate()
        if self.errors:
            return None
        ev = self.evaluate(tnorm, tconorm)
        if ev.cyclic:
            msg = "attack cycle among %s; values come from a damped fixed point" % ", ".join(ev.cyclic)
            if not ev.converged:
                msg += " that did NOT converge"
            self.warn("cycle", msg + " — read them as undecided unless one side is answered")
        supported = self.has_support()
        for nid in self.order:
            n = self.nodes[nid]
            if nid in supported and (is_num(n.get("truth")) or is_num(n.get("confidence"))):
                stated = self.base_value(nid)
                got = ev.values.get(nid)
                if got is not None and stated - got > 0.15:
                    self.warn("over-claim", "%s states %.2f but the graph supports only %.2f — lower the claim or add "
                                            "support" % (nid, stated, got))
                elif got is not None and got - stated > 0.15:
                    self.info("under-claim", "%s states %.2f; the graph supports %.2f" % (nid, stated, got))
        post, notes = self.bayes()
        for h, r in post.items():
            c = self.nodes[h].get("confidence")
            if is_num(c) and c - r["posterior"] > 0.15:
                self.warn("over-claim", "%s states confidence %.2f but the evidence gives a posterior of %.2f"
                          % (h, c, r["posterior"]))
        for e in self.valid_edges():
            if e["type"] == "contradicts":
                a, b = ev.values.get(e["from"]), ev.values.get(e["to"])
                if a is not None and b is not None and a > 0.5 and b > 0.5:
                    self.warn("inconsistency", "%s and %s contradict each other but both are accepted (%.2f, %.2f)"
                              % (e["from"], e["to"], a, b))
        self._causal_checks()
        self._independence_checks()
        for n_ in notes:
            self.info("bayes", n_)
        labels = self.grounded_labels()
        for nid in self.order:
            if self.ntype(nid) == "conclusion" and labels.get(nid) in ("OUT", "UNDEC"):
                self.warn("dialectical-status", "%s is %s under grounded semantics: an objection to it or to a step "
                                                "behind it is unanswered — answer it with a counter-argument "
                                                "('attacks'), mark it status 'rejected' with a reason, or concede "
                                                "and weaken the conclusion" % (nid, labels[nid]))
        # warnings the author has addressed explicitly: "acknowledged": [{"code": ..., "note": ...}]
        ack = {}
        for a in self.data.get("acknowledged") or []:
            if isinstance(a, str):
                ack[a] = ""
            elif isinstance(a, dict) and a.get("code"):
                ack[str(a["code"])] = str(a.get("note", ""))
        for i in self.issues:
            if i.level == "warning" and i.code in ack:
                i.level = "info"
                i.message += " (acknowledged%s)" % ((": " + ack[i.code]) if ack[i.code] else "")
        return ev

    def _causal_checks(self):
        parents, children = defaultdict(set), defaultdict(set)
        causal_pairs = []
        for e in self.valid_edges():
            if e["type"] == "causes":
                parents[e["to"]].add(e["from"])
                children[e["from"]].add(e["to"])
                causal_pairs.append((e["from"], e["to"], "causes"))
            elif e["type"] == "correlates":
                causal_pairs.append((e["from"], e["to"], "correlates"))
        if not causal_pairs:
            return

        def ancestors(x, removed=None):
            seen, stack = set(), [x]
            while stack:
                y = stack.pop()
                for p in parents[y]:
                    if p != removed and p not in seen:
                        seen.add(p)
                        stack.append(p)
            return seen

        reported = 0
        for x, y, kind in causal_pairs:
            common = ancestors(x) & ancestors(y, removed=x)
            common -= {x, y}
            for z in sorted(common):
                self.warn("confounder", "%s is a common cause of %s and %s: the %s link %s–%s may be partly or wholly "
                                        "spurious unless %s is adjusted for" % (z, x, y, kind, x, y, z))
                reported += 1
            if kind == "causes":
                for m in sorted(children[x] & parents[y]):
                    self.info("mediator", "%s mediates part of %s → %s; do not adjust for %s when estimating the "
                                          "total effect" % (m, x, y, m))
        for c in self.order:
            ps = sorted(parents[c])
            for i in range(len(ps)):
                for j in range(i + 1, len(ps)):
                    a, b = ps[i], ps[j]
                    if b not in parents[a] and a not in parents[b] and reported < 12:
                        self.info("collider", "%s is a collider of %s and %s: selecting or conditioning on %s can "
                                              "create a spurious %s–%s association" % (c, a, b, c, a, b))
                        reported += 1
        # feedback loops
        state = {}

        def dfs(u, path):
            state[u] = 1
            for v in children[u]:
                if state.get(v) == 1:
                    loop = path[path.index(v):] + [v] if v in path else [u, v]
                    self.info("feedback", "causal feedback loop %s: index the variables by time before "
                                          "using DAG reasoning" % " → ".join(loop))
                    return True
                if not state.get(v) and dfs(v, path + [v]):
                    return True
            state[u] = 2
            return False

        for u in list(children):
            if not state.get(u):
                if dfs(u, [u]):
                    break

    def _independence_checks(self):
        origin = defaultdict(set)
        for e in self.valid_edges():
            if e["type"] == "derived_from":
                origin[e["from"]].add(e["to"])

        def roots(x):
            seen, stack = {x}, [x]
            while stack:
                y = stack.pop()
                for o in origin[y]:
                    if o not in seen:
                        seen.add(o)
                        stack.append(o)
            return seen

        backers = defaultdict(list)
        for e in self.valid_edges():
            if e["type"] in ("supports", "evidence_for", "premise"):
                backers[e["to"]].append(e["from"])
        flagged = set()
        for target, items in backers.items():
            items = sorted(set(items))
            for i in range(len(items)):
                for j in range(i + 1, len(items)):
                    a, b = items[i], items[j]
                    shared = (roots(a) & roots(b))
                    if shared and (a, b) not in flagged:
                        flagged.add((a, b))
                        self.warn("not-independent", "%s and %s both back %s but share the origin %s; count them as "
                                                     "one line of evidence" % (a, b, target, ", ".join(sorted(shared))))


def topo_sort(ids, deps):
    idset = set(ids)
    indeg = {i: 0 for i in ids}
    rev = defaultdict(list)
    for i in ids:
        for d in deps.get(i, ()):
            if d in idset:
                indeg[i] += 1
                rev[d].append(i)
    q = deque(i for i in ids if indeg[i] == 0)
    out = []
    while q:
        x = q.popleft()
        out.append(x)
        for y in rev[x]:
            indeg[y] -= 1
            if indeg[y] == 0:
                q.append(y)
    done = set(out)
    return out, [i for i in ids if i not in done]


# ----------------------------------------------------------------------------
# rendering
# ----------------------------------------------------------------------------

MM_SHAPES = {
    "question": ('{"', '"}'),
    "fact": ('["', '"]'),
    "evidence": ('[/"', '"/]'),
    "definition": ('[\\"', '"\\]'),
    "rule": ('[["', '"]]'),
    "assumption": ('>"', '"]'),
    "hypothesis": ('{{"', '"}}'),
    "claim": ('("', '")'),
    "inference": ('(("', '"))'),
    "objection": ('[/"', '"\\]'),
    "conclusion": ('(["', '"])'),
    "gap": ('("', '")'),
    "entity": ('["', '"]'),
    "action": ('[\\"', '"/]'),
    "source": ('[("', '")]'),
}
PALETTE = {
    "question": ("#fffbe6", "#b59f00"), "fact": ("#e8f1fb", "#2f6db5"),
    "evidence": ("#eaf7ee", "#2e8b57"), "definition": ("#f3ecfa", "#7b4fb0"),
    "rule": ("#f3ecfa", "#7b4fb0"), "assumption": ("#fff4dc", "#c98a00"),
    "hypothesis": ("#fdf0e6", "#d2691e"), "claim": ("#f4f4f4", "#555555"),
    "inference": ("#ffffff", "#333333"), "objection": ("#fdecea", "#c0392b"),
    "conclusion": ("#e6f4ea", "#1e7e34"), "gap": ("#ffffff", "#999999"),
    "entity": ("#eef6f6", "#3a8c8c"), "action": ("#eef0fb", "#3d4db7"),
    "source": ("#f7f7f2", "#8a8a5c"),
}
MM_EDGES = {
    "premise": "-->", "concludes": "==>", "supports": "-->|supports|",
    "attacks": "-.->|attacks|", "undercuts": "-.->|undercuts|",
    "implies": "-->|implies|", "contradicts": "-.-|contradicts|",
    "equivalent": "---|equivalent|", "instance_of": "-.->|instance of|",
    "causes": "-->|causes|", "correlates": "-.-|correlates|",
    "evidence_for": "-->|for|", "evidence_against": "-.->|against|",
    "derived_from": "-.->|derived from|", "depends_on": "-->|depends on|",
    "part_of": "-->|part of|", "precedes": "-->|precedes|",
    "relates": "-->|relates|", "answers": "-.->|answers|",
}
RED_EDGES = {"attacks", "undercuts", "contradicts", "evidence_against"}


def wrap(text, width):
    words = str(text).split()
    lines, cur = [], ""
    for w in words:
        if len(w) > width:
            w = w[: width - 1] + "…"
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def mm_text(s):
    s = " ".join(str(s).split())
    return (s.replace('"', "#quot;").replace("<", "#lt;").replace(">", "#gt;")
            .replace("`", "'").replace("|", "/"))


def mm_id(nid):
    return nid + "_" if nid.lower() in MERMAID_RESERVED else nid


def badge(g, nid, ev):
    n = g.nodes[nid]
    parts = []
    if g.ntype(nid) == "inference":
        m = n.get("method", "")
        parts.append(METHOD_ABBREV.get(m, (m.split(".")[-1][:6] if m else "step")))
        s = n.get("strength")
        if is_num(s) and s < 1:
            parts.append("s %.2f" % s)
    else:
        if is_num(n.get("truth")):
            parts.append("μ %.2f" % n["truth"])
        if is_num(n.get("confidence")):
            parts.append("p %.2f" % n["confidence"])
        if is_num(n.get("prior")):
            parts.append("prior %.2f" % n["prior"])
    if ev is not None and nid in ev.values and (nid in g.has_support() or g.ntype(nid) == "inference"):
        parts.append("v %.2f" % ev.values[nid])
    return " · ".join(parts)


def render_mermaid(g, ev=None, direction="TD", width=34, max_lines=4):
    lines = ["flowchart " + direction]
    for nid in g.order:
        n = g.nodes[nid]
        t = n.get("type", "claim")
        op, cl = MM_SHAPES.get(t, ('["', '"]'))
        if t == "inference":
            label = badge(g, nid, ev) or "step"
            body = mm_text(label)
        else:
            text = ("? " if t == "gap" else "") + str(n.get("text", ""))
            wl = wrap(mm_text(text), width)
            if len(wl) > max_lines:
                wl = wl[:max_lines]
                wl[-1] = wl[-1].rstrip(".,;:") + " …"
            b = badge(g, nid, ev)
            body = "<b>%s</b> %s" % (nid, "<br/>".join(wl))
            if b:
                body += "<br/><i>%s</i>" % mm_text(b)
        lines.append("    %s%s%s%s" % (mm_id(nid), op, body, cl))
    red, thick = [], []
    k = 0
    for e in g.valid_edges():
        arrow = MM_EDGES[e["type"]]
        lab = None
        if e["type"] == "causes" and e.get("sign") == "-":
            arrow = "-->|causes −|"
        if e["type"] in EVIDENCE_EDGES and is_num(e.get("lr")):
            lab = "%s LR %.3g" % ("for" if e["type"] == "evidence_for" else "against", e["lr"])
        if e["type"] == "relates" and e.get("label"):
            lab = str(e["label"])
        w = e.get("weight")
        if is_num(w) and w < 1 and e["type"] in ("supports", "attacks", "undercuts", "causes", "evidence_for", "evidence_against"):
            if not lab:
                lab = arrow.split("|")[1] if "|" in arrow else e["type"]
            lab += " %.2f" % w
        if lab:
            head = arrow.split("|")[0]
            arrow = "%s|%s|" % (head, mm_text(lab))
        lines.append("    %s %s %s" % (mm_id(e["from"]), arrow, mm_id(e["to"])))
        if e["type"] in RED_EDGES:
            red.append(str(k))
        if e["type"] == "concludes":
            thick.append(str(k))
        k += 1
    for t, (fill, stroke) in PALETTE.items():
        extra = ",stroke-dasharray:5 5" if t == "gap" else (",stroke-width:2px" if t == "conclusion" else "")
        lines.append("    classDef %s fill:%s,stroke:%s,color:#1a1a1a%s" % (t, fill, stroke, extra))
    by_type = defaultdict(list)
    for nid in g.order:
        by_type[g.ntype(nid)].append(mm_id(nid))
    for t, ids in by_type.items():
        if t in PALETTE:
            lines.append("    class %s %s" % (",".join(ids), t))
    if red:
        lines.append("    linkStyle %s stroke:#c0392b,stroke-width:2px,color:#c0392b" % ",".join(red))
    return "\n".join(lines) + "\n"


DOT_SHAPES = {
    "question": "diamond", "fact": "box", "evidence": "parallelogram", "definition": "note",
    "rule": "component", "assumption": "cds", "hypothesis": "hexagon", "claim": "box",
    "inference": "circle", "objection": "trapezium", "conclusion": "box", "gap": "box",
    "entity": "box", "action": "invtrapezium", "source": "cylinder",
}


def dot_text(s):
    return str(s).replace("\\", "\\\\").replace('"', '\\"')


def render_dot(g, ev=None, width=30):
    out = ["digraph SRG {", '  rankdir=TB; node [fontname="Helvetica", fontsize=10]; edge [fontname="Helvetica", fontsize=9];']
    for nid in g.order:
        n = g.nodes[nid]
        t = n.get("type", "claim")
        fill, stroke = PALETTE.get(t, ("#ffffff", "#333333"))
        if t == "inference":
            label = badge(g, nid, ev) or "step"
        else:
            label = nid + ": " + "\\n".join(dot_text(x) for x in wrap(n.get("text", ""), width))
            b = badge(g, nid, ev)
            if b:
                label += "\\n" + dot_text(b)
        style = "filled"
        if t in ("claim", "conclusion"):
            style += ",rounded"
        if t == "gap":
            style += ",dashed"
        extra = ", peripheries=2" if t == "conclusion" else ""
        out.append('  "%s" [label="%s", shape=%s, style="%s", fillcolor="%s", color="%s"%s];'
                   % (nid, label if t != "inference" else dot_text(label), DOT_SHAPES.get(t, "box"), style, fill, stroke, extra))
    for e in g.valid_edges():
        ty = e["type"]
        attrs = []
        if ty not in ("premise", "concludes"):
            attrs.append('label="%s"' % dot_text(ty.replace("_", " ") + (" " + e["sign"] if ty == "causes" and e.get("sign") == "-" else "")))
        if ty == "concludes":
            attrs.append("penwidth=2")
        if ty in RED_EDGES:
            attrs.append('color="#c0392b", fontcolor="#c0392b", style=dashed')
        if ty in ("attacks", "undercuts"):
            attrs.append("arrowhead=tee")
        if ty in ("contradicts", "correlates", "equivalent"):
            attrs.append("dir=none")
        out.append('  "%s" -> "%s" [%s];' % (e["from"], e["to"], ", ".join(attrs)))
    out.append("}")
    return "\n".join(out) + "\n"


def render_outline(g, ev=None):
    inc_support = defaultdict(list)
    inc_attack = defaultdict(list)
    prem = defaultdict(list)
    for e in g.valid_edges():
        if e["type"] in ("concludes", "supports") or e["type"] in EVIDENCE_EDGES:
            inc_support[e["to"]].append(e)
        elif e["type"] == "premise":
            prem[e["to"]].append(e["from"])
        elif e["type"] in ATTACK_EDGES:
            inc_attack[e["to"]].append(e)
    roots = [n for n in g.order if g.ntype(n) == "conclusion"]
    if not roots:
        used_as_input = {e["from"] for e in g.valid_edges() if e["type"] in SUPPORT_EDGES}
        roots = [n for n in g.order if g.ntype(n) in PROPOSITIONAL and n not in used_as_input]
    lines, seen = [], set()

    def desc(nid):
        n = g.nodes[nid]
        t = g.ntype(nid)
        if t == "inference":
            s = "[%s] step %s" % (nid, n.get("method", "?"))
        else:
            s = "[%s] %s: %s" % (nid, t, " ".join(str(n.get("text", "")).split()))
        b = badge(g, nid, ev)
        return s + ("  (" + b + ")" if b else "")

    def walk(nid, depth, prefix):
        lines.append("  " * depth + prefix + desc(nid))
        if nid in seen:
            if inc_support[nid] or prem[nid] or inc_attack[nid]:
                lines.append("  " * (depth + 1) + "… (expanded above)")
            return
        seen.add(nid)
        for p in prem[nid]:
            walk(p, depth + 1, "├─ ")
        for e in inc_support[nid]:
            tag = {"concludes": "⇐ ", "supports": "⇐ supports: "}.get(e["type"], "⇐ %s: " % e["type"].replace("_", " "))
            walk(e["from"], depth + 1, tag)
        for e in inc_attack[nid]:
            walk(e["from"], depth + 1, "✗ attacked by: " if e["type"] == "attacks" else "⊘ undercut by: ")

    for r in roots:
        walk(r, 0, "")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_graphml(g, ev=None):
    keys = [("n_type", "node", "type"), ("n_text", "node", "text"), ("n_formal", "node", "formal"),
            ("n_truth", "node", "truth"), ("n_conf", "node", "confidence"), ("n_value", "node", "value"),
            ("n_method", "node", "method"), ("e_type", "edge", "type"), ("e_weight", "edge", "weight"),
            ("e_label", "edge", "label")]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">']
    for kid, dom, name in keys:
        typ = "double" if name in ("truth", "confidence", "value", "weight") else "string"
        out.append('  <key id="%s" for="%s" attr.name="%s" attr.type="%s"/>' % (kid, dom, name, typ))
    out.append('  <graph id="SRG" edgedefault="directed">')
    for nid in g.order:
        n = g.nodes[nid]
        out.append("    <node id=%s>" % quoteattr(nid))
        for kid, field in (("n_type", "type"), ("n_text", "text"), ("n_formal", "formal"), ("n_method", "method")):
            if n.get(field) is not None:
                out.append('      <data key="%s">%s</data>' % (kid, xml_escape(str(n[field]))))
        for kid, field in (("n_truth", "truth"), ("n_conf", "confidence")):
            if is_num(n.get(field)):
                out.append('      <data key="%s">%s</data>' % (kid, n[field]))
        if ev is not None and nid in ev.values:
            out.append('      <data key="n_value">%.6f</data>' % ev.values[nid])
        out.append("    </node>")
    for k, e in enumerate(g.valid_edges()):
        out.append("    <edge id=\"e%d\" source=%s target=%s>" % (k, quoteattr(e["from"]), quoteattr(e["to"])))
        out.append('      <data key="e_type">%s</data>' % e["type"])
        if is_num(e.get("weight")):
            out.append('      <data key="e_weight">%s</data>' % e["weight"])
        if e.get("label"):
            out.append('      <data key="e_label">%s</data>' % xml_escape(str(e["label"])))
        out.append("    </edge>")
    out.append("  </graph>")
    out.append("</graphml>")
    return "\n".join(out) + "\n"


def ttl_str(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "") + '"'


def render_turtle(g, ev=None):
    slug = re.sub(r"[^A-Za-z0-9]+", "-", str(g.data.get("title", "graph"))).strip("-").lower() or "graph"
    out = ["@prefix srg: <%s> ." % NS,
           "@prefix ex: <urn:srg:%s#> ." % slug,
           "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
           "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .", ""]
    for nid in g.order:
        n = g.nodes[nid]
        t = str(n.get("type", "claim"))
        props = ["a srg:%s" % (t[:1].upper() + t[1:]), "rdfs:label %s" % ttl_str(n.get("text", ""))]
        if n.get("formal"):
            props.append("srg:formal %s" % ttl_str(n["formal"]))
        for f in ("truth", "confidence", "strength", "prior"):
            if is_num(n.get(f)):
                props.append('srg:%s "%s"^^xsd:decimal' % (f, n[f]))
        if n.get("method"):
            props.append("srg:method %s" % ttl_str(n["method"]))
        if ev is not None and nid in ev.values:
            props.append('srg:value "%.6f"^^xsd:decimal' % ev.values[nid])
        out.append("ex:%s %s ." % (nid, " ;\n    ".join(props)))
    out.append("")
    for k, e in enumerate(g.valid_edges()):
        prop = re.sub(r"_(.)", lambda m: m.group(1).upper(), e["type"])
        out.append("ex:%s srg:%s ex:%s ." % (e["from"], prop, e["to"]))
        if any(is_num(e.get(f)) for f in ("weight", "lr", "likelihood")) or e.get("label"):
            props = ["a srg:Edge", "srg:source ex:%s" % e["from"], "srg:target ex:%s" % e["to"],
                     "srg:edgeType %s" % ttl_str(e["type"])]
            for f in ("weight", "lr", "likelihood"):
                if is_num(e.get(f)):
                    props.append('srg:%s "%s"^^xsd:decimal' % (f, e[f]))
            if e.get("label"):
                props.append("srg:label %s" % ttl_str(e["label"]))
            out.append("ex:edge%d %s ." % (k, " ;\n    ".join(props)))
    return "\n".join(out) + "\n"


RENDERERS = {"mermaid": render_mermaid, "dot": render_dot, "outline": render_outline,
             "graphml": render_graphml, "turtle": render_turtle}


# ----------------------------------------------------------------------------
# explanation scaffold
# ----------------------------------------------------------------------------

def explain(g, tnorm="min", tconorm="max"):
    ev = g.check(tnorm, tconorm)
    L = []
    title = g.data.get("title")
    L.append("## How the conclusion was reached" + (" — " + str(title) if title else ""))
    L.append("")
    if ev is None:
        L.append("The graph has structural errors, so it was not evaluated:")
        L.extend("- " + i.message for i in g.errors)
        return "\n".join(L) + "\n"
    q = [n for n in g.order if g.ntype(n) == "question"]
    if q or g.data.get("question"):
        L.append("**Question.** " + (str(g.nodes[q[0]]["text"]) if q else str(g.data.get("question"))))
        L.append("")
    L.append("**Starting points.** Values are fuzzy truth μ (how far a vague predicate applies) and probability p "
             "(how likely a crisp fact is); the base value is μ·p.")
    for nid in g.leaves():
        n = g.nodes[nid]
        src = n.get("source")
        src_s = ""
        if src:
            ids = src if isinstance(src, list) else [src]
            src_s = " — source: " + ", ".join(str(g.sources.get(s, {}).get("title", s)) for s in ids)
        flag = " ⚠ assumption" if g.ntype(nid) == "assumption" else ""
        if n.get("status") == "unverified":
            flag += " ⚠ unverified"
        L.append("- %s (%s, base %.2f): %s%s%s" % (nid, g.ntype(nid), ev.base[nid], n.get("text"), src_s, flag))
    L.append("")
    prem, concl, sup, att, und = g._incidence()
    steps = [n for n in g.order if g.ntype(n) == "inference"]
    if steps:
        L.append("**Steps** (t-norm %s, t-conorm %s; a chain is as strong as its weakest link under min)." % (tnorm, tconorm))
        deps = defaultdict(set)
        for t, lst in prem.items():
            deps[t].update(lst)
        for t, lst in concl.items():
            deps[t].update(lst)
        order, _ = topo_sort([n for n in g.order if g.ntype(n) in EVALUATED], deps)
        k = 0
        for nid in order:
            if g.ntype(nid) != "inference":
                continue
            k += 1
            n = g.nodes[nid]
            outs = [e["to"] for e in g.valid_edges() if e["from"] == nid and e["type"] == "concludes"]
            s = n.get("strength", 1.0)
            line = "%d. %s — %s, strength %.2f: from %s infer %s; step value %.2f." % (
                k, nid, n.get("method", "unspecified method"), s if is_num(s) else 1.0,
                ", ".join(prem[nid]) or "—", ", ".join(outs) or "—", ev.values.get(nid, 0.0))
            if n.get("text"):
                line += " (" + str(n["text"]) + ")"
            if n.get("why"):
                line += " Why this step: " + str(n["why"]).rstrip(".") + "."
            L.append(line)
        L.append("")
    attack_edges = [e for e in g.valid_edges() if e["type"] in ATTACK_EDGES]
    labels = g.grounded_labels()
    if attack_edges:
        L.append("**Objections and how they were handled.**")
        for e in attack_edges:
            without = g.evaluate(tnorm, tconorm, ignore_edges={e["_i"]}).values.get(e["to"])
            withv = ev.values.get(e["to"])
            kind = "undercuts the step" if e["type"] == "undercuts" else (
                "undermines the premise" if g.ntype(e["to"]) in LEAF_TYPES else "rebuts")
            L.append("- %s %s %s: \"%s\" (attacker value %.2f, status %s). Effect: %s goes from %s to %s."
                     % (e["from"], kind, e["to"], g.nodes[e["from"]].get("text"), ev.values.get(e["from"], 1.0),
                        labels.get(e["from"], "—"), e["to"], fmt(without), fmt(withv)))
        L.append("")
    concls = [n for n in g.order if g.ntype(n) == "conclusion"]
    if concls:
        L.append("**Conclusions.**")
        for nid in concls:
            n = g.nodes[nid]
            stated = ""
            if is_num(n.get("truth")) or is_num(n.get("confidence")):
                stated = "; stated %.2f" % g.base_value(nid)
            L.append("- %s: %s — supported to degree %.2f%s; grounded status %s."
                     % (nid, n.get("text"), ev.values.get(nid, 0.0), stated, labels.get(nid, "IN (unattacked)")))
        L.append("")
    post, notes = g.bayes()
    if post:
        L.append("**Probabilities.**")
        for h, r in post.items():
            L.append("- %s: prior %s → posterior %.3f (evidence: %s)." % (h, fmt(r["prior"]), r["posterior"],
                                                                         ", ".join(r["evidence"]) or "none"))
        for n_ in notes:
            L.append("  - " + n_)
        L.append("")
    targets = concls or [n for n in g.order if g.ntype(n) in ("claim", "hypothesis")][-1:]
    L.extend(xai_sections(g, targets, tnorm, tconorm))
    gaps = [n for n in g.order if g.ntype(n) == "gap"]
    if gaps:
        L.append("**Open questions.**")
        for nid in gaps:
            L.append("- %s: %s" % (nid, g.nodes[nid].get("text")))
        L.append("")
    warn = [i for i in g.issues if i.level in ("warning",)]
    if warn:
        L.append("**Checks to address.**")
        for i in warn:
            L.append("- " + i.message)
        L.append("")
    L.append("_The graph is an explicit reconstruction of the argument that can be checked step by step; it is not "
             "a record of hidden internal computation._")
    return "\n".join(L) + "\n"


def xai_sections(g, targets, tnorm="min", tconorm="max", threshold=0.5):
    """Markdown for the three explanation types: attribution, contrast, counterfactual."""
    L = []
    attr_lines, contrast_lines, cf_lines = [], [], []
    for t in targets:
        a = g.attribution(t, tnorm, tconorm)
        rows = [r for r in a["players"] if abs(r["contribution"]) > 0.005]
        if rows:
            attr_lines.append("- %s (%.2f, against %.2f with no premise established; Shapley values%s):" % (
                t, a["v_all"], a["v_none"], "" if a["exact"] else ", sampled"))
            for r in rows[:10]:
                attr_lines.append("  - %s %+.2f — %s" % (r["premise"], r["contribution"], g.nodes[r["premise"]].get("text")))
        contrast_lines.extend("- " + s for s in g.contrast(t, tnorm, tconorm))
        cf = g.counterfactuals(t, threshold, tnorm, tconorm)
        for r in cf["premises"][:4]:
            verb = "falls" if r["direction"] == "below" else "rises"
            cf_lines.append("- %s would %s if %s %s %s %.2f (now %.2f; a change of %.2f)." % (
                t, "no longer be accepted" if cf["accepted"] else "become accepted", r["premise"],
                verb, r["direction"], r["flip_at"], r["actual"], r["change"]))
        if not cf["premises"]:
            cf_lines.append("- No single premise, changed on its own, would %s %s: it rests on independent lines "
                            "of support or on background rules only." % ("overturn" if cf["accepted"] else "establish", t))
        for h in g.order:
            if g.ntype(h) == "hypothesis":
                p = g.prior_threshold(h, threshold)
                if p is not None:
                    cf_lines.append("- %s would reach a posterior of %.2f with a prior of %.3f (now %.3f)." % (
                        h, threshold, p, g.nodes[h].get("prior", 0.0)))
    if attr_lines:
        L.append("**What mattered most (attribution).** Each premise's share of the conclusion's support; "
                 "negative values are premises or objections that pull it down.")
        L.extend(attr_lines)
        L.append("")
    if contrast_lines:
        L.append("**Why this conclusion and not the alternative (contrast).**")
        L.extend(dict.fromkeys(contrast_lines))
        L.append("")
    if cf_lines:
        L.append("**Smallest change that would flip it (counterfactual).**")
        L.extend(dict.fromkeys(cf_lines))
        L.append("")
    return L


TEMPLATE = {
    "srg": SRG_VERSION,
    "title": "Starter graph",
    "domain": "general",
    "nodes": [
        {"id": "Q1", "type": "question", "text": "Does consequence B follow for case c?"},
        {"id": "R1", "type": "rule", "text": "If condition A holds, B follows unless exception E applies",
         "formal": "∀x (A(x) ∧ ¬E(x) → B(x))", "source": "S1"},
        {"id": "F1", "type": "fact", "text": "Condition A holds for case c", "confidence": 0.9, "source": "S2"},
        {"id": "I1", "type": "inference", "text": "Apply R1 to c", "method": "defeasible.default", "strength": 0.95,
         "why": "R1 governs cases like c and admits exceptions, so it is applied as a defeasible rule"},
        {"id": "X1", "type": "objection", "text": "Exception E may apply to c", "truth": 0.3},
        {"id": "F2", "type": "fact", "text": "Nothing in the record points to E", "confidence": 0.8, "source": "S2"},
        {"id": "C1", "type": "conclusion", "text": "B holds for case c"},
    ],
    "edges": [
        {"from": "R1", "to": "I1", "type": "premise"},
        {"from": "F1", "to": "I1", "type": "premise"},
        {"from": "I1", "to": "C1", "type": "concludes"},
        {"from": "X1", "to": "I1", "type": "undercuts"},
        {"from": "F2", "to": "X1", "type": "attacks"},
        {"from": "C1", "to": "Q1", "type": "answers"},
    ],
    "sources": [{"id": "S1", "title": "Where the rule comes from"}, {"id": "S2", "title": "Where the fact comes from"}],
}


# ----------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------

def load(path):
    if path == "-":
        text = sys.stdin.read()
    else:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        for m in re.finditer(r"```(?:json|srg)?[ \t]*\r?\n(.*?)```", text, re.S):
            try:
                obj = json.loads(m.group(1))
            except json.JSONDecodeError:
                continue
            if isinstance(obj, dict) and "nodes" in obj:
                return obj
        raise SystemExit("error: %s is not JSON and contains no fenced json block with 'nodes' (%s)" % (path, exc))


def print_issues(issues, stream):
    order = {"error": 0, "warning": 1, "info": 2}
    for i in sorted(issues, key=lambda x: order[x.level]):
        print(str(i), file=stream)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Semantic Reasoning Graph toolkit (SRG %s)" % SRG_VERSION)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p, needs_file=True):
        if needs_file:
            p.add_argument("file", help="graph .json, Markdown with a json block, or - for stdin")
        p.add_argument("--tnorm", choices=sorted(TNORMS), default="min")
        p.add_argument("--tconorm", choices=sorted(TCONORMS), default="max")
        p.add_argument("--json", action="store_true", help="machine-readable output")

    common(sub.add_parser("validate", help="structural checks only"))
    common(sub.add_parser("check", help="validate, evaluate and run reasoning checks"))
    pe = sub.add_parser("evaluate", help="value of every node")
    common(pe)
    pe.add_argument("--write", metavar="OUT", help="write the graph with computed 'value' fields to OUT")
    pr = sub.add_parser("render", help="draw the graph")
    common(pr)
    pr.add_argument("--format", choices=sorted(RENDERERS), default="mermaid")
    pr.add_argument("--direction", choices=["TD", "LR", "BT", "RL"], default="TD")
    pr.add_argument("--no-values", action="store_true", help="omit computed values from labels")
    pr.add_argument("-o", "--output", help="write to a file instead of stdout")
    common(sub.add_parser("explain", help="Markdown walk-through scaffold"))
    px = sub.add_parser("xai", help="attribution, contrastive and counterfactual explanations")
    common(px)
    px.add_argument("--target", action="append", help="node to explain (default: every conclusion)")
    px.add_argument("--threshold", type=float, default=0.5, help="acceptance threshold for counterfactuals")
    sub.add_parser("template", help="print a starter graph")
    a = ap.parse_args(argv)

    if a.cmd == "template":
        print(json.dumps(TEMPLATE, ensure_ascii=False, indent=2))
        return 0
    try:
        g = SRG(load(a.file))
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    if a.cmd == "validate":
        g.validate()
        if a.json:
            print(json.dumps({"ok": not g.errors, "issues": [i.as_dict() for i in g.issues]}, ensure_ascii=False, indent=2))
        else:
            print_issues(g.issues, sys.stdout)
            print("OK: %d nodes, %d edges, no structural errors" % (len(g.order), len(g.edges)) if not g.errors
                  else "FAILED: %d error(s)" % len(g.errors))
        return 1 if g.errors else 0

    if a.cmd == "check":
        ev = g.check(a.tnorm, a.tconorm)
        if a.json:
            out = {"ok": not g.errors, "issues": [i.as_dict() for i in g.issues]}
            if ev is not None:
                out["values"] = ev.values
                out["grounded"] = g.grounded_labels()
                out["bayes"] = g.bayes()[0]
            print(json.dumps(out, ensure_ascii=False, indent=2))
        else:
            print_issues(g.issues, sys.stdout)
            if ev is not None:
                labels = g.grounded_labels()
                for nid in g.order:
                    if g.ntype(nid) == "conclusion":
                        print("CONCLUSION %s = %.2f (grounded: %s)" % (nid, ev.values.get(nid, 0.0), labels.get(nid, "IN")))
                n_w = sum(1 for i in g.issues if i.level == "warning")
                print("OK: no structural errors; %d warning(s) to review" % n_w)
            else:
                print("FAILED: %d error(s)" % len(g.errors))
        return 1 if g.errors else 0

    g.validate()
    if g.errors:
        print_issues(g.errors, sys.stderr)
        print("FAILED: fix the structural errors first (run 'validate')", file=sys.stderr)
        return 1

    if a.cmd == "evaluate":
        ev = g.evaluate(a.tnorm, a.tconorm)
        post, notes = g.bayes()
        labels = g.grounded_labels()
        if a.write:
            data = json.loads(json.dumps(g.data))
            for n in data.get("nodes", []):
                if isinstance(n, dict) and n.get("id") in ev.values:
                    n["value"] = round(ev.values[n["id"]], 6)
                    if n["id"] in post:
                        n["posterior"] = round(post[n["id"]]["posterior"], 6)
            with open(a.write, "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False, indent=2)
                fh.write("\n")
        if a.json:
            print(json.dumps({"tnorm": a.tnorm, "tconorm": a.tconorm, "values": ev.values, "grounded": labels,
                              "bayes": post, "notes": notes, "cyclic": ev.cyclic, "converged": ev.converged},
                             ensure_ascii=False, indent=2))
        else:
            print("%-14s %-12s %6s %6s  %s" % ("node", "type", "base", "value", "grounded"))
            for nid in g.order:
                if nid in ev.values:
                    print("%-14s %-12s %6s %6.2f  %s" % (nid, g.ntype(nid), fmt(ev.base.get(nid)), ev.values[nid],
                                                         labels.get(nid, "")))
            for h, r in post.items():
                print("posterior %-10s prior %s → %.3f" % (h, fmt(r["prior"]), r["posterior"]))
            for n_ in notes:
                print("note: " + n_)
        return 0

    if a.cmd == "render":
        ev = None if a.no_values else g.evaluate(a.tnorm, a.tconorm)
        if a.format == "mermaid":
            text = render_mermaid(g, ev, a.direction)
        else:
            text = RENDERERS[a.format](g, ev)
        if a.output:
            with open(a.output, "w", encoding="utf-8") as fh:
                fh.write(text)
        else:
            sys.stdout.write(text)
        return 0

    if a.cmd == "explain":
        sys.stdout.write(explain(g, a.tnorm, a.tconorm))
        return 0

    if a.cmd == "xai":
        targets = a.target or [n for n in g.order if g.ntype(n) == "conclusion"]
        missing = [t for t in targets if t not in g.nodes]
        if missing:
            print("error: unknown node(s) %s" % ", ".join(missing), file=sys.stderr)
            return 1
        if a.json:
            out = {t: {"attribution": g.attribution(t, a.tnorm, a.tconorm),
                       "counterfactuals": g.counterfactuals(t, a.threshold, a.tnorm, a.tconorm),
                       "contrast": g.contrast(t, a.tnorm, a.tconorm)} for t in targets}
            print(json.dumps(out, ensure_ascii=False, indent=2))
        else:
            sys.stdout.write("\n".join(xai_sections(g, targets, a.tnorm, a.tconorm, a.threshold)) + "\n")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
