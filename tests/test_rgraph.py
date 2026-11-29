"""Tests for shared/scripts/rgraph.py (run: python -m unittest discover -s tests)."""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "shared", "scripts"))
import rgraph  # noqa: E402


def g(nodes, edges, **extra):
    d = {"srg": "1.0", "nodes": nodes, "edges": edges}
    d.update(extra)
    return rgraph.SRG(d)


def mp_graph(fact_conf=0.9, rule_truth=None, strength=None, objection=None):
    nodes = [
        {"id": "R1", "type": "rule", "text": "If A then B"},
        {"id": "F1", "type": "fact", "text": "A", "confidence": fact_conf},
        {"id": "I1", "type": "inference", "text": "MP", "method": "deduction.modus_ponens"},
        {"id": "C1", "type": "conclusion", "text": "B"},
    ]
    if rule_truth is not None:
        nodes[0]["truth"] = rule_truth
    if strength is not None:
        nodes[2]["strength"] = strength
    edges = [
        {"from": "R1", "to": "I1", "type": "premise"},
        {"from": "F1", "to": "I1", "type": "premise"},
        {"from": "I1", "to": "C1", "type": "concludes"},
    ]
    if objection is not None:
        nodes.append({"id": "X1", "type": "objection", "text": "not B", "truth": objection})
        edges.append({"from": "X1", "to": "C1", "type": "attacks"})
    return g(nodes, edges)


def codes(graph):
    return {i.code for i in graph.issues}


class Structure(unittest.TestCase):
    def test_valid_graph_has_no_errors(self):
        gr = mp_graph()
        gr.validate()
        self.assertEqual(gr.errors, [])

    def test_duplicate_and_bad_ids(self):
        gr = g([{"id": "A", "type": "fact", "text": "x"}, {"id": "A", "type": "fact", "text": "y"},
                {"id": "1bad", "type": "fact", "text": "z"}], [])
        gr.validate()
        self.assertIn("duplicate-id", codes(gr))
        self.assertIn("node-id", codes(gr))

    def test_dangling_edge_and_unknown_types(self):
        gr = g([{"id": "A", "type": "fakt", "text": "x"}], [{"from": "A", "to": "B", "type": "supports"},
                                                             {"from": "A", "to": "A", "type": "frobs"}])
        gr.validate()
        self.assertTrue({"node-type", "dangling-edge", "edge-type"} <= codes(gr))

    def test_range_errors(self):
        gr = g([{"id": "A", "type": "fact", "text": "x", "truth": 1.4},
                {"id": "B", "type": "claim", "text": "y"}],
               [{"from": "A", "to": "B", "type": "supports", "weight": -1}])
        gr.validate()
        self.assertEqual(len([i for i in gr.errors if i.code == "range"]), 2)

    def test_circular_reasoning_is_an_error(self):
        gr = g([{"id": "A", "type": "claim", "text": "a"}, {"id": "B", "type": "claim", "text": "b"}],
               [{"from": "A", "to": "B", "type": "supports"}, {"from": "B", "to": "A", "type": "supports"}])
        gr.validate()
        self.assertIn("circular-reasoning", codes(gr))

    def test_inference_shape_rules(self):
        gr = g([{"id": "I1", "type": "inference", "text": "s", "method": "ampliative.abduction"},
                {"id": "C", "type": "claim", "text": "c"}, {"id": "F", "type": "fact", "text": "f"}],
               [{"from": "F", "to": "C", "type": "premise"}, {"from": "F", "to": "I1", "type": "attacks"}])
        gr.validate()
        self.assertTrue({"premise-target", "inference-no-premise", "inference-no-conclusion",
                         "attack-target", "strength-missing"} <= codes(gr))


class Evaluation(unittest.TestCase):
    def test_modus_ponens_min(self):
        ev = mp_graph(fact_conf=0.9, rule_truth=0.8).evaluate()
        self.assertAlmostEqual(ev.values["C1"], 0.8)

    def test_tnorm_variants(self):
        gr = mp_graph(fact_conf=0.9, rule_truth=0.8)
        self.assertAlmostEqual(gr.evaluate("product").values["C1"], 0.72)
        self.assertAlmostEqual(gr.evaluate("lukasiewicz").values["C1"], 0.7)

    def test_truth_times_confidence(self):
        gr = g([{"id": "F", "type": "fact", "text": "f", "truth": 0.5, "confidence": 0.8}], [])
        self.assertAlmostEqual(gr.base_value("F"), 0.4)

    def test_attack_and_undercut(self):
        gr = mp_graph(fact_conf=1.0, objection=0.3)
        self.assertAlmostEqual(gr.evaluate().values["C1"], 0.7)
        gr2 = mp_graph(fact_conf=1.0, strength=0.9)
        gr2.data["nodes"].append({"id": "U", "type": "objection", "text": "exception", "truth": 0.4})
        gr2 = rgraph.SRG(dict(gr2.data, edges=gr2.data["edges"] + [{"from": "U", "to": "I1", "type": "undercuts"}]))
        self.assertAlmostEqual(gr2.evaluate().values["C1"], 0.6)

    def test_accrual_with_probsum(self):
        gr = g([{"id": "A", "type": "evidence", "text": "a", "confidence": 0.6},
                {"id": "B", "type": "evidence", "text": "b", "confidence": 0.5},
                {"id": "C", "type": "claim", "text": "c"}],
               [{"from": "A", "to": "C", "type": "supports"}, {"from": "B", "to": "C", "type": "supports"}])
        self.assertAlmostEqual(gr.evaluate().values["C"], 0.6)
        self.assertAlmostEqual(gr.evaluate(tconorm="probsum").values["C"], 0.8)

    def test_symmetric_attack_cycle_is_undecided(self):
        gr = g([{"id": "A", "type": "claim", "text": "a"}, {"id": "B", "type": "claim", "text": "b"}],
               [{"from": "A", "to": "B", "type": "attacks"}, {"from": "B", "to": "A", "type": "attacks"}])
        ev = gr.evaluate()
        self.assertTrue(ev.cyclic)
        self.assertAlmostEqual(ev.values["A"], 0.5, places=6)
        self.assertEqual(gr.grounded_labels()["A"], "UNDEC")

    def test_structured_grounded_labels(self):
        gr = rgraph.SRG(rgraph.TEMPLATE)
        lab = gr.grounded_labels()
        self.assertEqual(lab["F2"], "IN")
        self.assertEqual(lab["X1"], "OUT")
        self.assertEqual(lab["I1"], "IN")
        self.assertEqual(lab["C1"], "IN")
        data = json.loads(json.dumps(rgraph.TEMPLATE))
        data["edges"] = [e for e in data["edges"] if e["to"] != "X1"]
        lab2 = rgraph.SRG(data).grounded_labels()
        self.assertEqual(lab2["I1"], "OUT")
        self.assertEqual(lab2["C1"], "OUT")

    def test_rejected_status(self):
        gr = mp_graph(fact_conf=1.0, objection=None)
        gr.data["nodes"].append({"id": "X1", "type": "objection", "text": "x", "status": "rejected"})
        gr = rgraph.SRG(dict(gr.data, edges=gr.data["edges"] + [{"from": "X1", "to": "C1", "type": "attacks"}]))
        self.assertAlmostEqual(gr.evaluate().values["C1"], 1.0)
        self.assertEqual(gr.grounded_labels()["C1"], "IN")


class Bayes(unittest.TestCase):
    def test_binary_lr(self):
        gr = g([{"id": "H", "type": "hypothesis", "text": "disease", "prior": 0.01},
                {"id": "E", "type": "evidence", "text": "test positive"}],
               [{"from": "E", "to": "H", "type": "evidence_for", "lr": 18}])
        post, _ = gr.bayes()
        self.assertAlmostEqual(post["H"]["posterior"], 0.009 / 0.0585, places=6)

    def test_group_mode(self):
        gr = g([{"id": "H1", "type": "hypothesis", "text": "a", "prior": 0.5, "group": "dx"},
                {"id": "H2", "type": "hypothesis", "text": "b", "prior": 0.5, "group": "dx"},
                {"id": "E", "type": "evidence", "text": "e"}],
               [{"from": "E", "to": "H1", "type": "evidence_for", "likelihood": 0.8},
                {"from": "E", "to": "H2", "type": "evidence_against", "likelihood": 0.2}])
        post, _ = gr.bayes()
        self.assertAlmostEqual(post["H1"]["posterior"], 0.8)
        self.assertAlmostEqual(post["H2"]["posterior"], 0.2)

    def test_posterior_feeds_argument(self):
        gr = g([{"id": "H", "type": "hypothesis", "text": "h", "prior": 0.5},
                {"id": "E", "type": "evidence", "text": "e"},
                {"id": "C", "type": "conclusion", "text": "c"}],
               [{"from": "E", "to": "H", "type": "evidence_for", "lr": 3},
                {"from": "H", "to": "C", "type": "supports"}])
        self.assertAlmostEqual(gr.evaluate().values["C"], 0.75)

    def test_overclaimed_posterior_warns(self):
        gr = g([{"id": "H", "type": "hypothesis", "text": "h", "prior": 0.1, "confidence": 0.9},
                {"id": "E", "type": "evidence", "text": "e"}],
               [{"from": "E", "to": "H", "type": "evidence_for", "lr": 2}])
        gr.check()
        self.assertIn("over-claim", codes(gr))


class ReasoningChecks(unittest.TestCase):
    def test_overclaim(self):
        gr = mp_graph(fact_conf=0.5)
        gr.data["nodes"][3]["confidence"] = 0.95
        gr = rgraph.SRG(gr.data)
        gr.check()
        self.assertIn("over-claim", codes(gr))

    def test_confounder_mediator_collider(self):
        gr = g([{"id": "Ice", "type": "claim", "text": "ice cream sales"},
                {"id": "Drown", "type": "claim", "text": "drownings"},
                {"id": "Heat", "type": "fact", "text": "hot weather"}],
               [{"from": "Heat", "to": "Ice", "type": "causes"}, {"from": "Heat", "to": "Drown", "type": "causes"},
                {"from": "Ice", "to": "Drown", "type": "correlates"}])
        gr.check()
        self.assertIn("confounder", codes(gr))
        gr2 = g([{"id": "X", "type": "claim", "text": "x"}, {"id": "M", "type": "claim", "text": "m"},
                 {"id": "Y", "type": "claim", "text": "y"}, {"id": "Z", "type": "claim", "text": "z"}],
                [{"from": "X", "to": "M", "type": "causes"}, {"from": "M", "to": "Y", "type": "causes"},
                 {"from": "X", "to": "Y", "type": "causes"}, {"from": "Z", "to": "Y", "type": "causes"}])
        gr2.check()
        self.assertIn("mediator", codes(gr2))
        self.assertIn("collider", codes(gr2))

    def test_shared_origin_is_not_independent(self):
        gr = g([{"id": "O", "type": "source", "text": "original post"},
                {"id": "E1", "type": "evidence", "text": "outlet A"},
                {"id": "E2", "type": "evidence", "text": "outlet B"},
                {"id": "C", "type": "claim", "text": "event happened"}],
               [{"from": "E1", "to": "O", "type": "derived_from"}, {"from": "E2", "to": "O", "type": "derived_from"},
                {"from": "E1", "to": "C", "type": "supports"}, {"from": "E2", "to": "C", "type": "supports"}])
        gr.check()
        self.assertIn("not-independent", codes(gr))

    def test_contradiction_accepted(self):
        gr = g([{"id": "A", "type": "fact", "text": "a"}, {"id": "B", "type": "fact", "text": "not a"}],
               [{"from": "A", "to": "B", "type": "contradicts"}])
        gr.check()
        self.assertIn("inconsistency", codes(gr))

    def test_sensitivity_marks_critical_premise(self):
        gr = mp_graph(fact_conf=0.9)
        rows = gr.sensitivity(["C1"])["C1"]
        leaves = {r["leaf"]: r for r in rows}
        self.assertTrue(leaves["F1"]["critical"])
        self.assertAlmostEqual(leaves["F1"]["if_false"], 0.0)


class Explainability(unittest.TestCase):
    def test_shapley_splits_weakest_link_evenly(self):
        a = mp_graph(fact_conf=0.9, rule_truth=0.95).attribution("C1")
        contrib = {r["premise"]: r["contribution"] for r in a["players"]}
        self.assertTrue(a["exact"])
        self.assertAlmostEqual(contrib["R1"], 0.45)
        self.assertAlmostEqual(contrib["F1"], 0.45)
        self.assertAlmostEqual(sum(contrib.values()), a["v_all"] - a["v_none"])

    def test_shapley_objection_is_negative_and_efficient(self):
        a = mp_graph(fact_conf=1.0, objection=0.3).attribution("C1")
        contrib = {r["premise"]: r["contribution"] for r in a["players"]}
        self.assertLess(contrib["X1"], 0)
        self.assertAlmostEqual(sum(contrib.values()), a["v_all"] - a["v_none"])

    def test_sampled_shapley_is_close_to_exact(self):
        gr = mp_graph(fact_conf=1.0, objection=0.3)
        exact = {r["premise"]: r["contribution"] for r in gr.attribution("C1")["players"]}
        approx = gr.attribution("C1", max_exact=0, permutations=3000)
        self.assertFalse(approx["exact"])
        for r in approx["players"]:
            self.assertAlmostEqual(r["contribution"], exact[r["premise"]], delta=0.03)

    def test_background_rules_are_held_fixed(self):
        gr = mp_graph(fact_conf=0.9)
        self.assertEqual(gr.players(), ["F1"])
        self.assertEqual(set(gr.players(include_background=True)), {"R1", "F1"})
        a = gr.attribution("C1")
        self.assertAlmostEqual(a["players"][0]["contribution"], 0.9)

    def test_counterfactual_thresholds(self):
        cf = mp_graph(fact_conf=1.0, objection=0.3).counterfactuals("C1")
        self.assertTrue(cf["accepted"])
        rows = {r["premise"]: r for r in cf["premises"]}
        self.assertAlmostEqual(rows["X1"]["flip_at"], 0.5, places=6)
        self.assertEqual(rows["X1"]["direction"], "above")
        self.assertAlmostEqual(rows["F1"]["flip_at"], 0.5, places=6)
        self.assertEqual(cf["premises"][0]["premise"], "X1")

    def test_prior_threshold(self):
        gr = g([{"id": "H", "type": "hypothesis", "text": "disease", "prior": 0.01},
                {"id": "E", "type": "evidence", "text": "test positive"}],
               [{"from": "E", "to": "H", "type": "evidence_for", "lr": 18}])
        self.assertAlmostEqual(gr.prior_threshold("H"), 1 / 19, places=6)

    def test_contrast_mentions_answered_objection(self):
        lines = rgraph.SRG(rgraph.TEMPLATE).contrast("C1")
        self.assertTrue(any("X1" in s and "answered by F2" in s for s in lines))

    def test_missing_why_warns(self):
        gr = mp_graph()
        gr.validate()
        self.assertIn("why-missing", codes(gr))

    def test_xai_cli(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump(rgraph.TEMPLATE, fh)
            path = fh.name
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                self.assertEqual(rgraph.main(["xai", path, "--json"]), 0)
            out = json.loads(buf.getvalue())
            self.assertIn("C1", out)
            self.assertIn("attribution", out["C1"])
        finally:
            os.unlink(path)


class RenderingAndCli(unittest.TestCase):
    def test_all_renderers(self):
        gr = rgraph.SRG(rgraph.TEMPLATE)
        ev = gr.evaluate()
        mm = rgraph.render_mermaid(gr, ev)
        self.assertTrue(mm.startswith("flowchart TD"))
        self.assertIn('I1(("', mm)
        self.assertIn("linkStyle", mm)
        self.assertIn("digraph SRG", rgraph.render_dot(gr, ev))
        self.assertIn("[C1] conclusion", rgraph.render_outline(gr, ev))
        self.assertIn("<graphml", rgraph.render_graphml(gr, ev))
        self.assertIn("srg:premise", rgraph.render_turtle(gr, ev))

    def test_mermaid_escapes_and_reserved_ids(self):
        gr = g([{"id": "end", "type": "fact", "text": 'He said "x < y" | z'}], [])
        mm = rgraph.render_mermaid(gr)
        self.assertIn("end_[", mm)
        self.assertIn("#quot;", mm)
        self.assertIn("#lt;", mm)
        self.assertNotIn("| z", mm)

    def test_markdown_input_and_cli(self):
        md = "Some text\n\n```json\n" + json.dumps(rgraph.TEMPLATE) + "\n```\n"
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as fh:
            fh.write(md)
            path = fh.name
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                code = rgraph.main(["check", path])
            self.assertEqual(code, 0)
            self.assertIn("CONCLUSION C1", buf.getvalue())
            buf = io.StringIO()
            with redirect_stdout(buf):
                rgraph.main(["explain", path])
            self.assertIn("How the conclusion was reached", buf.getvalue())
        finally:
            os.unlink(path)

    def test_template_is_clean(self):
        gr = rgraph.SRG(rgraph.TEMPLATE)
        gr.check()
        self.assertEqual([i for i in gr.issues if i.level in ("error", "warning")], [])


if __name__ == "__main__":
    unittest.main()
