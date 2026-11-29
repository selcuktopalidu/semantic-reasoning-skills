#!/usr/bin/env python3
"""
model_audit.py - exhaustive checks for game logic, workflows and on-chain processes.

Two kinds of model (JSON; the formats are in the skill's references/model-checking.md or
references/smart-contract-security.md):

  efsm   extended finite-state machine: control states, variables, guarded transitions
         with effects, goals, legitimate end states, invariants and variable bounds
  petri  Petri net or workflow net: places, transitions with input and output arcs,
         an initial and a final marking

The script explores every reachable configuration breadth-first, so every trace it
reports is a shortest one, and reports

  efsm   goal unreachable; soft-locks with their point of no return; deadlocks;
         unreachable states; transitions that can never fire; invariant violations;
         variables leaving their bounds (runaway resources, infinite-money loops);
         ambiguous rules (one event, several different outcomes)
  petri  workflow-net soundness (option to complete, proper completion, no dead
         transitions) and places whose tokens grow past max_tokens

Usage
  python model_audit.py MODEL.json                  Markdown report
  python model_audit.py MODEL.json --json           findings as JSON
  python model_audit.py MODEL.json --srg OUT.json   also write a semantic reasoning graph
  python model_audit.py MODEL.json --mermaid        state diagram (efsm) or net (petri)

Exit code 0 = no findings, 1 = findings, 2 = invalid model. Python 3.8+, standard library only.
A model check proves properties of the model, not of the code it was taken from.
"""

from __future__ import annotations

import argparse
import json
import operator
import re
import sys
from collections import defaultdict, deque

OPS = {"==": operator.eq, "!=": operator.ne, "<": operator.lt, "<=": operator.le,
       ">": operator.gt, ">=": operator.ge}
EFFECT_OPS = {"=", "+=", "-="}
SEVERITY_ORDER = {"critical": 0, "major": 1, "minor": 2, "info": 3}

PROPERTIES = {
    "goal-unreachable": "Every goal of the design must be reachable from the start",
    "soft-lock": "From every reachable situation the goal must remain reachable unless the situation is a legitimate end (no soft-lock)",
    "deadlock": "Every situation that is not a legitimate end must allow at least one action (no deadlock)",
    "unreachable-state": "Every state of the design must be reachable (no dead content)",
    "dead-transition": "Every rule or transition must be able to fire in some reachable situation",
    "invariant": "Declared invariants must hold in every reachable situation",
    "bound": "Variables must stay within their declared bounds (no runaway resources)",
    "ambiguous": "One event in one situation must have one outcome, or an explicit priority (determinism)",
    "option-to-complete": "From every reachable marking the final marking must remain reachable (option to complete)",
    "proper-completion": "When the end place is marked, no other tokens may remain (proper completion)",
    "unbounded": "No place may accumulate tokens without bound",
}
FIXES = {
    "goal-unreachable": "Add or repair the path to the goal; check the guards on the transitions that lead to it.",
    "soft-lock": "Keep the goal reachable after this move: add an alternative route or resource, make the move reversible, or forbid it while it would strand the player.",
    "deadlock": "Give this situation an exit, or declare it a legitimate end state if that is intended.",
    "unreachable-state": "Connect the state to the rest of the design or remove it.",
    "dead-transition": "Relax the guard, fix its source state, or remove the rule.",
    "invariant": "Guard the transition that breaks the invariant or correct its effect.",
    "bound": "Cap the variable, add a sink, or guard the transition that pushes it out of range.",
    "ambiguous": "Make the guards mutually exclusive or state which rule takes priority.",
    "option-to-complete": "Make sure every branch can reach the end: match each AND-split with an AND-join and each XOR-split with an XOR-join.",
    "proper-completion": "Remove the leftover tokens: join parallel branches before the end, or cancel the remaining work.",
    "unbounded": "Bound the loop that keeps producing tokens, or consume them downstream.",
}


class ModelError(Exception):
    pass


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------

def resolve(val, env):
    if isinstance(val, dict) and "var" in val:
        if val["var"] not in env:
            raise ModelError("unknown variable %r" % val["var"])
        return env[val["var"]]
    return val


def holds(conds, env):
    for c in conds or []:
        var, op, val = c
        if var not in env:
            raise ModelError("unknown variable %r in condition %r" % (var, c))
        try:
            if not OPS[op](env[var], resolve(val, env)):
                return False
        except TypeError:
            raise ModelError("cannot compare %r with %r in %r" % (env[var], val, c))
    return True


def apply_effects(effects, env):
    new = dict(env)
    for var, op, val in effects or []:
        v = resolve(val, new)
        if op == "=":
            new[var] = v
        elif op == "+=":
            new[var] = new[var] + v
        elif op == "-=":
            new[var] = new[var] - v
    return new


def fmt_conds(conds):
    return " and ".join("%s %s %s" % (c[0], c[1], json.dumps(c[2]) if not isinstance(c[2], dict) else c[2]["var"])
                        for c in conds or [])


def fmt_effects(effects):
    return ", ".join("%s %s %s" % (e[0], e[1], json.dumps(e[2]) if not isinstance(e[2], dict) else e[2]["var"])
                     for e in effects or [])


def finding(kind, severity, title, detail, trace=None, where=None):
    return {"kind": kind, "severity": severity, "title": title, "detail": detail,
            "property": PROPERTIES.get(kind, ""), "fix": FIXES.get(kind, ""),
            "trace": trace or [], "where": where}


# ----------------------------------------------------------------------------
# EFSM
# ----------------------------------------------------------------------------

def check_efsm_model(m):
    if "initial" not in m:
        raise ModelError("efsm model needs 'initial'")
    if not isinstance(m.get("transitions"), list) or not m["transitions"]:
        raise ModelError("efsm model needs a non-empty 'transitions' list")
    variables = m.get("variables", {}) or {}
    if not isinstance(variables, dict):
        raise ModelError("'variables' must be an object of name: initial value")
    seen = set()
    for i, t in enumerate(m["transitions"]):
        if not isinstance(t, dict) or "from" not in t or "to" not in t:
            raise ModelError("transitions[%d] needs 'from' and 'to'" % i)
        t.setdefault("id", "t%d" % (i + 1))
        if t["id"] in seen:
            raise ModelError("duplicate transition id %r" % t["id"])
        seen.add(t["id"])
        for c in t.get("guard", []) or []:
            if not (isinstance(c, list) and len(c) == 3 and c[1] in OPS):
                raise ModelError("%s: guard conditions are [variable, op, value] with op in %s" % (t["id"], " ".join(OPS)))
            if c[0] not in variables:
                raise ModelError("%s: guard uses unknown variable %r" % (t["id"], c[0]))
        for e in t.get("effect", []) or []:
            if not (isinstance(e, list) and len(e) == 3 and e[1] in EFFECT_OPS):
                raise ModelError("%s: effects are [variable, op, value] with op in = += -=" % t["id"])
            if e[0] not in variables:
                raise ModelError("%s: effect uses unknown variable %r" % (t["id"], e[0]))
    for inv in m.get("invariants", []) or []:
        if not isinstance(inv, dict) or "condition" not in inv:
            raise ModelError("invariants are objects with 'id', 'text' and 'condition'")
    for v, b in (m.get("bounds", {}) or {}).items():
        if v not in variables or not (isinstance(b, list) and len(b) == 2):
            raise ModelError("bounds map a declared variable to [min, max] (problem with %r)" % v)


def audit_efsm(m):
    check_efsm_model(m)
    variables = dict(m.get("variables", {}) or {})
    names = sorted(variables)
    bounds = {v: tuple(b) for v, b in (m.get("bounds", {}) or {}).items()}
    goals = set(m.get("goals", []) or [])
    goal_cond = m.get("goal_condition", []) or []
    terminal = set(m.get("terminal", []) or []) | goals
    max_states = int(m.get("max_states", 200000))
    by_from = defaultdict(list)
    for t in m["transitions"]:
        by_from[t["from"]].append(t)
    declared = set(m.get("states", []) or []) | {m["initial"]} | goals | set(m.get("terminal", []) or [])
    for t in m["transitions"]:
        declared.update((t["from"], t["to"]))

    def key(state, env):
        return (state, tuple(env[v] for v in names))

    start = key(m["initial"], variables)
    configs = {start: (m["initial"], variables)}
    parent = {start: None}
    order = [start]
    out_edges = defaultdict(list)
    enabled_ever = set()
    bound_hits = {}
    ambiguous = {}
    truncated = False
    q = deque([start])
    while q:
        k = q.popleft()
        state, env = configs[k]
        by_event = defaultdict(list)
        for t in by_from.get(state, []):
            if not holds(t.get("guard"), env):
                continue
            enabled_ever.add(t["id"])
            new_env = apply_effects(t.get("effect"), env)
            by_event[t.get("event", t["id"])].append(t)
            viol = [(v, new_env[v]) for v, (lo, hi) in bounds.items()
                    if isinstance(new_env[v], (int, float)) and not isinstance(new_env[v], bool)
                    and not (lo <= new_env[v] <= hi)]
            if viol:
                for v, val in viol:
                    bound_hits.setdefault((t["id"], v), (k, t, val))
                continue
            nk = key(t["to"], new_env)
            out_edges[k].append((t, nk))
            if nk not in configs:
                if len(configs) >= max_states:
                    truncated = True
                    continue
                configs[nk] = (t["to"], new_env)
                parent[nk] = (k, t)
                order.append(nk)
                q.append(nk)
        for ev, ts in by_event.items():
            outcomes = {(t["to"], json.dumps(t.get("effect", []), sort_keys=True)) for t in ts}
            if len(ts) > 1 and len(outcomes) > 1:
                ambiguous.setdefault((state, ev), (k, sorted(t["id"] for t in ts)))

    def trace(k, extra=None):
        steps = []
        while parent.get(k) is not None:
            pk, t = parent[k]
            steps.append(t)
            k = pk
        steps.reverse()
        if extra is not None:
            steps.append(extra)
        out, cur = [m["initial"]], m["initial"]
        for t in steps:
            out.append("—%s→ %s" % (t.get("event", t["id"]), t["to"]))
            cur = t["to"]
        return " ".join(out)

    def env_str(k):
        _, env = configs[k]
        return ", ".join("%s=%s" % (v, json.dumps(env[v])) for v in names) or "no variables"

    goal_keys = [k for k in order if configs[k][0] in goals and holds(goal_cond, configs[k][1])]
    rev = defaultdict(list)
    for k, lst in out_edges.items():
        for t, nk in lst:
            rev[nk].append(k)
    co = set(goal_keys)
    dq = deque(goal_keys)
    while dq:
        x = dq.popleft()
        for y in rev[x]:
            if y not in co:
                co.add(y)
                dq.append(y)

    F = []
    reached_states = {configs[k][0] for k in order}
    if goals and not goal_keys:
        F.append(finding("goal-unreachable", "critical", "No goal is reachable",
                         "None of the %d reachable configurations satisfies the goal (%s%s)."
                         % (len(order), ", ".join(sorted(goals)), "; " + fmt_conds(goal_cond) if goal_cond else "")))
    if goals and goal_keys:
        seen_t = set()
        for k in order:
            if k not in co:
                continue
            for t, nk in out_edges[k]:
                if nk in co or configs[nk][0] in terminal or t["id"] in seen_t:
                    continue
                seen_t.add(t["id"])
                stuck = not out_edges.get(nk)
                F.append(finding(
                    "soft-lock", "critical", "Point of no return: %s" % t.get("event", t["id"]),
                    "After '%s' (transition %s) in state %s the goal can never be reached again; the player %s. "
                    "Variables at that point: %s." % (t.get("event", t["id"]), t["id"], configs[k][0],
                                                      "is stuck" if stuck else "can keep acting but never win",
                                                      env_str(nk)),
                    trace(k, t), t["id"]))
    for k in order:
        st = configs[k][0]
        if not out_edges.get(k) and st not in terminal:
            F.append(finding("deadlock", "critical" if not goals else "major", "Deadlock in state %s" % st,
                             "No action is possible in %s with %s, and it is not a legitimate end state." % (st, env_str(k)),
                             trace(k), st))
            if sum(1 for f in F if f["kind"] == "deadlock") >= 5:
                break
    for st in sorted(declared - reached_states):
        F.append(finding("unreachable-state", "major", "Unreachable state %s" % st,
                         "No reachable configuration is in state %s; its content can never be seen." % st, None, st))
    for t in m["transitions"]:
        if t["id"] not in enabled_ever:
            F.append(finding("dead-transition", "major", "Transition %s can never fire" % t["id"],
                             "'%s' from %s%s is never enabled in any reachable configuration."
                             % (t.get("event", t["id"]), t["from"], (" [" + fmt_conds(t.get("guard")) + "]") if t.get("guard") else ""),
                             None, t["id"]))
    for inv in m.get("invariants", []) or []:
        for k in order:
            if not holds(inv["condition"], configs[k][1]):
                F.append(finding("invariant", "major", "Invariant broken: %s" % inv.get("text", inv.get("id", "")),
                                 "Invariant %s (%s) fails in state %s with %s."
                                 % (inv.get("id", "?"), fmt_conds(inv["condition"]), configs[k][0], env_str(k)),
                                 trace(k), inv.get("id")))
                break
    for (tid, v), (k, t, val) in sorted(bound_hits.items()):
        lo, hi = bounds[v]
        F.append(finding("bound", "major", "%s leaves its bounds via %s" % (v, tid),
                         "Firing %s in state %s would set %s to %s, outside [%s, %s]; repeated, this is a runaway "
                         "resource or an exploit loop." % (tid, configs[k][0], v, json.dumps(val), lo, hi),
                         trace(k, t), tid))
    for (st, ev), (k, tids) in sorted(ambiguous.items()):
        F.append(finding("ambiguous", "minor", "Ambiguous rule: '%s' in %s" % (ev, st),
                         "Transitions %s are all enabled for '%s' in %s with %s and lead to different outcomes."
                         % (", ".join(tids), ev, st, env_str(k)), trace(k), st))
    ranges = {}
    for v in names:
        vals = [configs[k][1][v] for k in order]
        if vals and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in vals):
            ranges[v] = [min(vals), max(vals)]
    stats = {"configurations": len(order), "states_reached": len(reached_states), "states_declared": len(declared),
             "transitions": len(m["transitions"]), "truncated": truncated, "goals_reached": bool(goal_keys),
             "variable_ranges": ranges}
    return F, stats


# ----------------------------------------------------------------------------
# Petri nets
# ----------------------------------------------------------------------------

def check_petri_model(m):
    if not isinstance(m.get("places"), list) or not m["places"]:
        raise ModelError("petri model needs a non-empty 'places' list")
    if not isinstance(m.get("transitions"), list) or not m["transitions"]:
        raise ModelError("petri model needs a non-empty 'transitions' list")
    places = set(m["places"])
    seen = set()
    for i, t in enumerate(m["transitions"]):
        t.setdefault("id", "t%d" % (i + 1))
        if t["id"] in seen:
            raise ModelError("duplicate transition id %r" % t["id"])
        seen.add(t["id"])
        for side in ("in", "out"):
            arcs = t.get(side, {}) or {}
            if not isinstance(arcs, dict):
                raise ModelError("%s: '%s' must map places to arc weights" % (t["id"], side))
            for p, w in arcs.items():
                if p not in places or not isinstance(w, int) or w < 1:
                    raise ModelError("%s: bad arc %s %r" % (t["id"], p, w))
    for side in ("initial", "final"):
        for p, w in (m.get(side, {}) or {}).items():
            if p not in places or not isinstance(w, int) or w < 0:
                raise ModelError("%s marking: bad entry %s %r" % (side, p, w))


def audit_petri(m):
    check_petri_model(m)
    places = list(m["places"])
    idx = {p: i for i, p in enumerate(places)}
    max_states = int(m.get("max_states", 100000))
    max_tokens = int(m.get("max_tokens", 50))
    trans = []
    for t in m["transitions"]:
        pre = [0] * len(places)
        post = [0] * len(places)
        for p, w in (t.get("in") or {}).items():
            pre[idx[p]] = w
        for p, w in (t.get("out") or {}).items():
            post[idx[p]] = w
        trans.append((t, pre, post))

    def marking(d):
        v = [0] * len(places)
        for p, w in (d or {}).items():
            v[idx[p]] = w
        return tuple(v)

    def mstr(mk):
        parts = ["%s%s" % (("%d·" % c) if c > 1 else "", places[i]) for i, c in enumerate(mk) if c]
        return "[" + ", ".join(parts) + "]" if parts else "[]"

    M0, Mf = marking(m.get("initial")), marking(m.get("final"))
    parent = {M0: None}
    order = [M0]
    out_edges = defaultdict(list)
    enabled_ever = set()
    unbounded = {}
    truncated = False
    q = deque([M0])
    while q:
        mk = q.popleft()
        for t, pre, post in trans:
            if all(mk[i] >= pre[i] for i in range(len(places))):
                enabled_ever.add(t["id"])
                nm = tuple(mk[i] - pre[i] + post[i] for i in range(len(places)))
                over = [places[i] for i in range(len(places)) if nm[i] > max_tokens]
                if over:
                    for p in over:
                        unbounded.setdefault(p, (mk, t))
                    continue
                out_edges[mk].append((t, nm))
                if nm not in parent:
                    if len(parent) >= max_states:
                        truncated = True
                        continue
                    parent[nm] = (mk, t)
                    order.append(nm)
                    q.append(nm)

    def trace(mk, extra=None):
        steps = []
        while parent.get(mk) is not None:
            pm, t = parent[mk]
            steps.append(t)
            mk = pm
        steps.reverse()
        if extra is not None:
            steps.append(extra)
        out = [mstr(M0)]
        cur = list(M0)
        for t in steps:
            for p, w in (t.get("in") or {}).items():
                cur[idx[p]] -= w
            for p, w in (t.get("out") or {}).items():
                cur[idx[p]] += w
            out.append("—%s→ %s" % (t.get("label", t["id"]), mstr(tuple(cur))))
        return " ".join(out)

    rev = defaultdict(list)
    for mk, lst in out_edges.items():
        for t, nm in lst:
            rev[nm].append(mk)
    co = set()
    if Mf in parent:
        co.add(Mf)
        dq = deque([Mf])
        while dq:
            x = dq.popleft()
            for y in rev[x]:
                if y not in co:
                    co.add(y)
                    dq.append(y)
    F = []
    if Mf not in parent:
        F.append(finding("option-to-complete", "critical", "The final marking is unreachable",
                         "None of the %d reachable markings equals the final marking %s." % (len(order), mstr(Mf))))
    else:
        seen_t = set()
        for mk in order:
            if mk not in co:
                continue
            for t, nm in out_edges[mk]:
                if nm in co or t["id"] in seen_t:
                    continue
                seen_t.add(t["id"])
                stuck = not out_edges.get(nm)
                F.append(finding("option-to-complete", "critical", "No way to finish after %s" % t.get("label", t["id"]),
                                 "Firing %s from %s reaches %s, from which the final marking %s is unreachable (%s)."
                                 % (t["id"], mstr(mk), mstr(nm), mstr(Mf), "deadlock" if stuck else "livelock or dead end"),
                                 trace(mk, t), t["id"]))
    for mk in order:
        if mk != Mf and all(mk[i] >= Mf[i] for i in range(len(places))) and any(Mf):
            left = tuple(mk[i] - Mf[i] for i in range(len(places)))
            F.append(finding("proper-completion", "major", "Improper completion",
                             "The end is marked in %s while tokens remain in %s." % (mstr(mk), mstr(left)),
                             trace(mk), None))
            break
    for t, _, _ in trans:
        if t["id"] not in enabled_ever:
            F.append(finding("dead-transition", "major", "Transition %s can never fire" % t["id"],
                             "'%s' is never enabled in any reachable marking." % t.get("label", t["id"]), None, t["id"]))
    for p, (mk, t) in sorted(unbounded.items()):
        F.append(finding("unbounded", "major", "Place %s grows past %d tokens" % (p, max_tokens),
                         "Firing %s from %s pushes %s above max_tokens; the net is probably unbounded."
                         % (t["id"], mstr(mk), p), trace(mk, t), p))
    sources = [p for p in places if not any((t.get("out") or {}).get(p) for t in m["transitions"])]
    sinks = [p for p in places if not any((t.get("in") or {}).get(p) for t in m["transitions"])]
    notes = []
    if len(sources) != 1 or len(sinks) != 1:
        notes.append("not a workflow net in the strict sense: %d source place(s) and %d sink place(s)" % (len(sources), len(sinks)))
    stats = {"markings": len(order), "places": len(places), "transitions": len(trans), "truncated": truncated,
             "final_reachable": Mf in parent, "notes": notes}
    return F, stats


# ----------------------------------------------------------------------------
# outputs
# ----------------------------------------------------------------------------

def report(m, F, stats):
    kind = m.get("kind")
    L = ["# Model audit: %s" % m.get("name", "model"), ""]
    if kind == "efsm":
        L.append("Explored %d configurations over %d of %d declared states%s." % (
            stats["configurations"], stats["states_reached"], stats["states_declared"],
            " (TRUNCATED at max_states: results are partial)" if stats["truncated"] else ""))
        if stats["variable_ranges"]:
            L.append("Observed variable ranges: " + ", ".join("%s ∈ [%s, %s]" % (v, a, b) for v, (a, b) in stats["variable_ranges"].items()) + ".")
    else:
        L.append("Explored %d reachable markings of %d places and %d transitions%s." % (
            stats["markings"], stats["places"], stats["transitions"],
            " (TRUNCATED at max_states: results are partial)" if stats["truncated"] else ""))
        for n in stats.get("notes", []):
            L.append("Note: " + n + ".")
    L.append("")
    if not F:
        L.append("No violations of the audited properties were found%s." % (
            " in the explored part" if stats.get("truncated") else ""))
        return "\n".join(L) + "\n"
    L.append("%d finding(s): %s." % (len(F), ", ".join("%d %s" % (sum(1 for f in F if f["severity"] == s), s)
                                                      for s in ("critical", "major", "minor") if any(f["severity"] == s for f in F))))
    L.append("")
    for i, f in enumerate(sorted(F, key=lambda f: SEVERITY_ORDER[f["severity"]]), 1):
        L.append("## %d. [%s] %s" % (i, f["severity"], f["title"]))
        L.append("")
        L.append(f["detail"])
        if f["trace"]:
            L.append("")
            L.append("Shortest trace: `%s`" % f["trace"])
        L.append("")
        L.append("Property: %s. Fix: %s" % (f["property"], f["fix"]))
        L.append("")
    return "\n".join(L)


def build_srg(m, F, stats):
    name = m.get("name", "model")
    n_cfg = stats.get("configurations", stats.get("markings", 0))
    truncated = stats.get("truncated")
    nodes = [
        {"id": "Q1", "type": "question", "text": "Does %s satisfy the audited properties?" % name},
        {"id": "A1", "type": "assumption", "text": "The model faithfully encodes the rules or workflow as written",
         "status": "assumed"},
        {"id": "G1", "type": "gap", "text": "Fidelity of the model to the implemented game or system is untested"},
    ]
    edges = [{"from": "G1", "to": "A1", "type": "relates", "label": "threatens"}]
    method = "ampliative.induction" if truncated else "deduction.model_checking"
    why = ("Breadth-first search of the reachable configurations was cut off at max_states, so the result covers only "
           "the explored part" if truncated else
           "Breadth-first search explored all %d reachable configurations, so a violation found is a concrete "
           "shortest counterexample and an absence is a proof for the model" % n_cfg)
    kinds = sorted({f["kind"] for f in F}) or (["goal-unreachable", "soft-lock", "deadlock", "invariant"]
                                                if m.get("kind") == "efsm" else ["option-to-complete", "proper-completion",
                                                                                 "dead-transition"])
    for j, k in enumerate(kinds, 1):
        nodes.append({"id": "R%d" % j, "type": "rule", "text": PROPERTIES[k], "role": "property"})
    rid = {k: "R%d" % j for j, k in enumerate(kinds, 1)}
    if F:
        for i, f in enumerate(F, 1):
            nodes.append({"id": "E%d" % i, "type": "evidence", "role": "trace",
                          "text": ("Trace: " + f["trace"]) if f["trace"] else f["detail"], "confidence": 1.0})
            step = {"id": "I%d" % i, "type": "inference", "text": "check: %s" % f["kind"], "method": method, "why": why}
            if truncated:
                step["strength"] = 0.9
            nodes.append(step)
            nodes.append({"id": "F%d" % i, "type": "claim", "role": "finding", "text": "%s [%s]" % (f["title"], f["severity"])})
            nodes.append({"id": "T%d" % i, "type": "action", "text": f["fix"]})
            edges += [{"from": "A1", "to": "I%d" % i, "type": "premise"},
                      {"from": rid[f["kind"]], "to": "I%d" % i, "type": "premise"},
                      {"from": "E%d" % i, "to": "I%d" % i, "type": "premise"},
                      {"from": "I%d" % i, "to": "F%d" % i, "type": "concludes"},
                      {"from": "F%d" % i, "to": "C1", "type": "supports"},
                      {"from": "T%d" % i, "to": "F%d" % i, "type": "relates", "label": "fixes"}]
        crit = sum(1 for f in F if f["severity"] == "critical")
        nodes.append({"id": "C1", "type": "conclusion",
                      "text": "%s violates the audited properties: %d finding(s), %d critical" % (name, len(F), crit)})
    else:
        nodes.append({"id": "E1", "type": "evidence", "confidence": 1.0,
                      "text": "Explored %d configurations; no audited property is violated" % n_cfg})
        step = {"id": "I1", "type": "inference", "text": "exhaustive check", "method": method, "why": why}
        if truncated:
            step["strength"] = 0.6
        nodes.append(step)
        nodes.append({"id": "C1", "type": "conclusion", "text": "All audited properties hold for the model of %s" % name})
        edges += [{"from": "A1", "to": "I1", "type": "premise"}, {"from": "E1", "to": "I1", "type": "premise"},
                  {"from": "I1", "to": "C1", "type": "concludes"}]
        edges += [{"from": r, "to": "I1", "type": "premise"} for r in rid.values()]
    edges.append({"from": "C1", "to": "Q1", "type": "answers"})
    return {"srg": "1.0", "title": "Audit of %s" % name, "domain": "game-workflow", "nodes": nodes, "edges": edges}


def mm_id(s):
    s = re.sub(r"[^A-Za-z0-9_]", "_", str(s))
    if not s or not s[0].isalpha():
        s = "s_" + s
    return s + "_" if s.lower() in ("end", "state", "note", "class", "classdef", "direction") else s


def mermaid(m):
    if m.get("kind") == "efsm":
        L = ["stateDiagram-v2"]
        states = {m["initial"]} | set(m.get("states", []) or []) | set(m.get("goals", []) or [])
        for t in m["transitions"]:
            states.update((t["from"], t["to"]))
        for s in sorted(states):
            if mm_id(s) != s:
                L.append('    state "%s" as %s' % (str(s).replace('"', "'"), mm_id(s)))
        L.append("    [*] --> %s" % mm_id(m["initial"]))
        for t in m["transitions"]:
            label = t.get("event", t["id"])
            if t.get("guard"):
                label += " [" + fmt_conds(t["guard"]) + "]"
            if t.get("effect"):
                label += " / " + fmt_effects(t["effect"])
            label = label.replace(":", "꞉").replace('"', "'")
            L.append("    %s --> %s : %s" % (mm_id(t["from"]), mm_id(t["to"]), label))
        for g in sorted(set(m.get("goals", []) or [])):
            L.append("    %s --> [*]" % mm_id(g))
        return "\n".join(L) + "\n"
    L = ["flowchart LR"]
    for p in m["places"]:
        L.append('    %s(("%s"))' % (mm_id("p_" + p), p))
    for t in m["transitions"]:
        L.append('    %s["%s"]' % (mm_id("t_" + t["id"]), str(t.get("label", t["id"])).replace('"', "'")))
        for p, w in (t.get("in") or {}).items():
            L.append("    %s -->%s %s" % (mm_id("p_" + p), ("|%d|" % w) if w > 1 else "", mm_id("t_" + t["id"])))
        for p, w in (t.get("out") or {}).items():
            L.append("    %s -->%s %s" % (mm_id("t_" + t["id"]), ("|%d|" % w) if w > 1 else "", mm_id("p_" + p)))
    return "\n".join(L) + "\n"


def audit(m):
    kind = m.get("kind")
    if kind == "efsm":
        return audit_efsm(m)
    if kind == "petri":
        return audit_petri(m)
    raise ModelError("'kind' must be 'efsm' or 'petri'")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Exhaustive checks for game logic (EFSM) and workflows (Petri nets)")
    ap.add_argument("model", help="model JSON file, or - for stdin")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    ap.add_argument("--srg", metavar="OUT", help="write a semantic reasoning graph of the findings to OUT")
    ap.add_argument("--mermaid", action="store_true", help="print a Mermaid diagram of the model")
    a = ap.parse_args(argv)
    try:
        if a.model == "-":
            text = sys.stdin.read()
        else:
            with open(a.model, encoding="utf-8") as fh:
                text = fh.read()
        m = json.loads(text)
        if a.mermaid:
            if m.get("kind") == "efsm":
                check_efsm_model(m)
            elif m.get("kind") == "petri":
                check_petri_model(m)
            sys.stdout.write(mermaid(m))
            return 0
        F, stats = audit(m)
    except (ModelError, json.JSONDecodeError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    if a.srg:
        with open(a.srg, "w", encoding="utf-8") as fh:
            json.dump(build_srg(m, F, stats), fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    if a.json:
        print(json.dumps({"model": m.get("name"), "kind": m.get("kind"), "stats": stats, "findings": F},
                         ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(report(m, F, stats))
    return 1 if F else 0


if __name__ == "__main__":
    sys.exit(main())
