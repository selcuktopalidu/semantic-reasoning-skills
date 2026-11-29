"""Tests for shared/scripts/model_audit.py (synced into the game, workflow and blockchain audit skills)."""
import copy
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "shared", "scripts"))
import model_audit as ma  # noqa: E402
import rgraph  # noqa: E402


def load(name):
    with open(os.path.join(ROOT, "examples", "models", name), encoding="utf-8") as fh:
        return json.load(fh)


def kinds(findings):
    return [f["kind"] for f in findings]


def efsm(transitions, **kw):
    m = {"kind": "efsm", "name": "t", "initial": "a", "variables": {}, "goals": ["goal"], "transitions": transitions}
    m.update(kw)
    return m


class Efsm(unittest.TestCase):
    def test_vault_soft_lock_and_deadlock(self):
        F, stats = ma.audit(load("vault-level.json"))
        self.assertFalse(stats["truncated"])
        soft = [f for f in F if f["kind"] == "soft-lock"]
        self.assertEqual({f["where"] for f in soft}, {"t3", "t7"})
        self.assertIn("open_armory", next(f for f in soft if f["where"] == "t3")["trace"])
        self.assertIn("deadlock", kinds(F))

    def test_fixed_vault_is_clean(self):
        m = load("vault-level.json")
        for t in m["transitions"]:
            if t["id"] == "t3":
                t.pop("effect")          # the armory door no longer consumes the key
            if t["id"] == "t7":
                t["guard"] = [["artifact", "==", True]]   # cannot leave the vault empty-handed
        F, _ = ma.audit(m)
        self.assertEqual(F, [])

    def test_stablecoin_fast_mint_breaks_backing(self):
        m = load("stablecoin-mint.json")
        F, stats = ma.audit(m)
        self.assertFalse(stats["truncated"])
        self.assertEqual(stats["configurations"], 13)
        inv = {f["where"]: f for f in F if f["kind"] == "invariant"}
        self.assertEqual(set(inv), {"inv1", "inv2"})
        self.assertEqual(kinds(F), ["invariant", "invariant"])
        self.assertEqual(inv["inv1"]["trace"].count("—"), 2)      # deposit_initiated, fast_mint
        self.assertEqual(inv["inv2"]["trace"].count("—"), 3)      # ... then deposit_reversed
        self.assertTrue(inv["inv2"]["trace"].endswith("—deposit_reversed→ operating"))

    def test_stablecoin_without_fast_mint_is_clean(self):
        m = load("stablecoin-mint.json")
        m["transitions"] = [t for t in m["transitions"] if t["event"] != "fast_mint"]
        F, _ = ma.audit(m)
        self.assertEqual(F, [])

    def test_goal_unreachable(self):
        F, _ = ma.audit(efsm([{"from": "a", "to": "b", "event": "go"}, {"from": "b", "to": "a", "event": "back"}],
                             states=["goal"]))
        self.assertIn("goal-unreachable", kinds(F))

    def test_unreachable_state_and_dead_transition(self):
        F, _ = ma.audit(efsm([{"from": "a", "to": "goal", "event": "win"},
                              {"from": "secret", "to": "goal", "event": "warp"}]))
        self.assertIn("unreachable-state", kinds(F))
        self.assertIn("dead-transition", kinds(F))

    def test_invariant_and_bound(self):
        m = efsm([{"from": "a", "to": "a", "event": "farm", "effect": [["coins", "+=", 10]]},
                  {"from": "a", "to": "goal", "event": "win", "guard": [["coins", ">=", 20]]}],
                 variables={"coins": 0}, bounds={"coins": [0, 50]},
                 invariants=[{"id": "inv", "text": "coins stay below 30", "condition": [["coins", "<", 30]]}])
        F, _ = ma.audit(m)
        self.assertIn("invariant", kinds(F))
        self.assertIn("bound", kinds(F))

    def test_ambiguous_rule(self):
        F, _ = ma.audit(efsm([{"from": "a", "to": "goal", "event": "roll"}, {"from": "a", "to": "b", "event": "roll"},
                              {"from": "b", "to": "goal", "event": "go"}]))
        self.assertIn("ambiguous", kinds(F))

    def test_terminal_states_are_not_soft_locks(self):
        F, _ = ma.audit(efsm([{"from": "a", "to": "goal", "event": "win"}, {"from": "a", "to": "lost", "event": "lose"}],
                             terminal=["lost"]))
        self.assertEqual(F, [])

    def test_invalid_model(self):
        with self.assertRaises(ma.ModelError):
            ma.audit(efsm([{"from": "a", "to": "goal", "guard": [["missing", "==", 1]]}]))


class Petri(unittest.TestCase):
    def test_unsound_order_process(self):
        F, stats = ma.audit(load("order-workflow.json"))
        self.assertFalse(stats["final_reachable"])
        self.assertIn("option-to-complete", kinds(F))
        self.assertIn("proper-completion", kinds(F))

    def test_sound_order_process(self):
        m = load("order-workflow.json")
        m["transitions"] = [t for t in m["transitions"] if t["id"] != "t5"]
        m["transitions"][-1]["in"] = {"paid": 1, "packed": 1}
        F, stats = ma.audit(m)
        self.assertEqual(F, [])
        self.assertTrue(stats["final_reachable"])

    def test_xor_split_and_join_deadlock(self):
        m = {"kind": "petri", "places": ["i", "a", "b", "o"],
             "transitions": [{"id": "x1", "in": {"i": 1}, "out": {"a": 1}}, {"id": "x2", "in": {"i": 1}, "out": {"b": 1}},
                             {"id": "join", "in": {"a": 1, "b": 1}, "out": {"o": 1}}],
             "initial": {"i": 1}, "final": {"o": 1}}
        F, _ = ma.audit(m)
        self.assertIn("option-to-complete", kinds(F))
        self.assertIn("dead-transition", kinds(F))

    def test_unbounded_place(self):
        m = {"kind": "petri", "places": ["i", "q", "o"], "max_tokens": 5,
             "transitions": [{"id": "spawn", "in": {"i": 1}, "out": {"i": 1, "q": 1}},
                             {"id": "end", "in": {"i": 1}, "out": {"o": 1}}],
             "initial": {"i": 1}, "final": {"o": 1}}
        F, _ = ma.audit(m)
        self.assertIn("unbounded", kinds(F))


class Outputs(unittest.TestCase):
    def test_srg_is_clean_with_and_without_findings(self):
        for m in (load("vault-level.json"), load("order-workflow.json")):
            F, stats = ma.audit(copy.deepcopy(m))
            g = rgraph.SRG(ma.build_srg(m, F, stats))
            g.check()
            self.assertEqual([str(i) for i in g.issues if i.level in ("error", "warning")], [])
        m = load("order-workflow.json")
        m["transitions"] = [t for t in m["transitions"] if t["id"] != "t5"]
        m["transitions"][-1]["in"] = {"paid": 1, "packed": 1}
        F, stats = ma.audit(m)
        g = rgraph.SRG(ma.build_srg(m, F, stats))
        g.check()
        self.assertEqual([str(i) for i in g.issues if i.level in ("error", "warning")], [])

    def test_cli_exit_codes_and_mermaid(self):
        path = os.path.join(ROOT, "examples", "models", "vault-level.json")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(ma.main([path, "--json"]), 1)
        self.assertEqual(json.loads(buf.getvalue())["kind"], "efsm")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(ma.main([path, "--mermaid"]), 0)
        self.assertTrue(buf.getvalue().startswith("stateDiagram-v2"))
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write('{"kind": "efsm"}')
            bad = fh.name
        try:
            self.assertEqual(ma.main([bad]), 2)
        finally:
            os.unlink(bad)


if __name__ == "__main__":
    unittest.main()
