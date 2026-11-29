---
name: proof-and-problem-solving
description: Rigorous mathematical proof and scientific problem solving, shown as a semantic reasoning graph of definitions, hypotheses, lemmas and steps. Follows Polya's method, chooses a proof strategy from the logical form of the goal (direct, contrapositive, contradiction, cases, induction, construction, double counting, invariants, extremal principle), checks every theorem's hypotheses, quantifier order, edge cases and division by zero, verifies computations and identities in code and optionally in Lean, and for physics, chemistry and engineering problems checks units, dimensions, limiting cases, symmetry, conservation laws and orders of magnitude. Returns the solution, a Mermaid dependency graph of the proof and an account of how and why each step was chosen. Use it for proofs, olympiad and exam problems, checking a proof for gaps, mathematics or science homework, derivations, and judging scientific hypotheses or experiments, even without a request for a graph.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+; sympy or a proof assistant help but are not required.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Proof and problem solving

A proof is a dependency graph: definitions and hypotheses at the bottom, lemmas and steps in between, the theorem on top, and every edge justified. A gap is a node in that graph, not a phrase like "clearly". Build the graph as you solve, and the explanation of *why* each step was taken comes with it. Strategies, error catalogues and verification recipes are in `references/proof-techniques.md`.

## Understand

Name the unknown, the data and the conditions. Fix notation, draw a figure if there is one, try small or special cases, and restate the goal with explicit quantifiers. Decide whether the statement is even true: a quick search for a counterexample is cheaper than a failed proof.

## Plan: let the goal's form choose the strategy

- P → Q: assume P and derive Q; or prove ¬Q → ¬P; or assume P ∧ ¬Q and derive a contradiction.
- ∀x P(x): take an arbitrary x; for ℕ or recursively built objects, induction (weak, strong, structural); "without loss of generality" only with the symmetry that justifies it stated.
- ∃x P(x): construct a witness, or argue non-constructively (contradiction, pigeonhole, probabilistic method).
- P ↔ Q: both directions. Uniqueness: existence plus "any two are equal". Set equality: double inclusion.
- Inequalities: AM–GM, Cauchy–Schwarz, convexity and Jensen, rearrangement, smoothing. Counting: bijections, double counting, inclusion–exclusion. Processes: invariants and monovariants. Optimisation and existence: the extremal principle.
- Stuck: solve a smaller or more special case, generalise, work backwards from the goal, change representation, or find a related solved problem.

## Execute

For every step record what is claimed, what justifies it (a definition, an axiom, an earlier lemma, a named theorem whose hypotheses you have checked), and why this step is taken (its role in the plan; it goes in the step's `why`). Watch the usual failure points: quantifier order, empty, zero and boundary cases, dividing by something that might be zero, squaring both sides of an equation or inequality, exchanging limits, sums or integrals, circular use of the result, proving the converse, and "it is easy to see".

## Look back

Check small cases numerically; compute or simplify symbolically in code (sympy) when available; make sure every hypothesis was used (an unused one signals an error or a stronger theorem); look for a second proof or a counterexample to a key lemma; for critical claims, formalise in a proof assistant such as Lean when one is available. Then state what the proof actually shows, no more.

## Science and engineering problems

State the model and its assumptions (frictionless, ideal gas, small angles); work in SI units; check dimensions of every equation; check limiting and special cases, symmetry and conservation laws; estimate the order of magnitude first; propagate measurement uncertainty; compare the result with known values. For hypotheses and experiments: falsifiability, controls, confounders, replication, statistical versus practical significance, and what a p-value does and does not say (`references/causal-reasoning.md`).

## Graph roles and values

Use `role`: `definition`, `axiom`, `hypothesis`, `lemma`, `case`, `base_case`, `inductive_step`, `goal`, `counterexample`. Lemma dependencies use `depends_on`. In pure mathematics every proven node has value 1 and an unproven step is a `gap`; use probabilities only for empirical inputs, measurements, or steps you checked numerically but not proved.

<!-- BEGIN SHARED: rigor-rules -->
## Rigor rules

- One proposition per node. Resolve pronouns; normalise dates, units and currencies (`references/nlp-extraction.md`).
- Name the method of every step and say in its `why` field why that rule or method is warranted here. Call a step deductive only when its rule is strict and all its premises are present (`references/formal-logic.md`).
- Keep vagueness (μ) apart from uncertainty (p) (`references/fuzzy-logic.md`). Unknown is a `gap`, not 0.5.
- Answer why and what-if questions causally, never from correlation alone (`references/causal-reasoning.md`).
- Do arithmetic in code when you can; otherwise show every step so it can be checked.
- Never invent a source, citation, statute, case, standard, dataset or figure. Mark what you could not verify as `unverified` and say so in the answer.
- State the strongest objection to your own conclusion and answer it, or concede and weaken the conclusion.
<!-- END SHARED: rigor-rules -->

<!-- BEGIN SHARED: output-contract -->
## Output

Give three parts, in this order and in the user's language.

1. **Answer.** The conclusion in plain words, with a calibrated confidence and the conditions it rests on.
2. **Reasoning graph.** A Mermaid `flowchart TD` of the semantic reasoning graph: only the nodes that carry the argument (usually 6–25), drawn with the conventions in `references/graph-spec.md` (read it before the first graph in a conversation). Show μ (fuzzy truth) and p (probability) where they matter. If you can run code, or the user wants machine-readable output, also write the JSON form and run `python scripts/rgraph.py check graph.json` and `explain graph.json`; fix every error before answering.
3. **How and why I reasoned.** Explain the graph; do not argue a second time.
   - *How*: the facts and rules used and the method of each step.
   - *Why*: why each rule or method applies here (its warrant), why the strongest rival conclusion or objection loses (contrast), and which premises carry most of the weight (attribution).
   - *What if*: the smallest change in the facts or values that would flip the answer (counterfactual), and what is still unknown.

Build the graph before settling on the answer; if the graph does not support the answer, change the answer. Present the graph as an explicit, checkable reconstruction of the argument, not as a record of hidden internal computation. A quick factual question can get a short answer without a graph unless the user asks for one.
<!-- END SHARED: output-contract -->

## Boundaries

When the work looks like graded coursework, still help, and favour explanation so that the student can reproduce the argument. Never attribute a theorem to a source you cannot identify, and never call a heuristic or numerical check a proof.

## Files

`references/proof-techniques.md` (strategies, templates, error catalogue, toolboxes, verification in code and Lean, science checks); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check that the proof graph has no circularity or unsupported step.
