---
name: semantic-reasoning-graph
description: Rigorous, explainable reasoning for any question, shown as a semantic reasoning graph. Combines formal logic (validity, syllogisms, quantifiers, deontic and defeasible rules), NLP-grade reading of the source text, causal inference (confounders, interventions, counterfactuals), Bayesian updating and fuzzy logic for vague terms, then returns the answer, a Mermaid graph of premises, inference steps, objections and conclusions, and a plain account of how the conclusion was reached. Use it whenever the user asks to reason carefully, justify an answer step by step, check whether an argument is valid, map or diagram an argument, fact-check a claim, weigh rival explanations, analyse a decision, or see how a conclusion was reached, even if no graph is mentioned. Domain skills from the same collection (legal, medical, financial, Islamic finance, proof, game and workflow audit, code audit, OSINT) build on this method.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Semantic reasoning graph

Reason about the question the way a careful logician would, and show the argument as a semantic graph the user can check: every premise, every step and its method, every objection, and where the uncertainty sits. The graph is built during the reasoning and constrains the answer.

If a domain skill from this collection fits the question better (law, medicine, finance, Islamic finance, mathematics and science, game or workflow logic, code, open-source intelligence), use it; this skill is the shared core and covers everything else.

## Method

1. **Frame the question.** Restate it in one sentence. Fix the scope: who, where, when, which population, which rules or jurisdiction. Decide what kind of question it is, because that decides the tools: *does it follow?* (deduction), *is it true?* (evidence), *why / what if?* (causal), *how far does a vague term apply?* (fuzzy), *what should be done?* (decision under uncertainty). Many questions mix kinds; split them.
2. **Read the material.** Turn the question and any text into atomic propositions with their sources, quantifiers, modalities, negations and vague terms (`references/nlp-extraction.md`). Separate what a source says from what is established.
3. **Formalise what carries weight.** Give the key rules and claims a formal form: propositional, first-order, syllogistic, deontic or temporal (`references/formal-logic.md`). Formalisation is where hidden premises and quantifier shifts show up.
4. **Choose the mode of each step.** Strict rule → deduction. Rule with exceptions → defeasible step plus its exceptions as undercutters. Rival explanations → hypotheses in one group, updated by evidence with likelihood ratios. Generalisation from cases → induction, with sample size and representativeness. Why / what-if → a causal graph and the rung of the question (`references/causal-reasoning.md`). Vague predicate → a membership function and a truth degree (`references/fuzzy-logic.md`).
5. **Build the graph** with the node and edge types of `references/graph-spec.md`: facts, evidence, rules, definitions and assumptions at the bottom; inference steps in the middle; conclusions on top; objections attacking claims, premises or steps; gaps for missing facts.
6. **Stress-test.** Steelman the strongest objection of each kind (rebut the conclusion, undermine a premise, undercut a step). Scan for the fallacies in formal-logic.md. Check consistency. Make sure every rival hypothesis was actually tested. Ask what single change would flip the answer.
7. **Conclude.** The conclusion's confidence can be no higher than the graph supports: under the default weakest-link reading, no higher than its weakest essential premise or step.

## Evaluating an argument someone else made

Reconstruct it charitably: supply unstated premises as explicit `assumption` nodes, choose the reading that makes the argument strongest, then test validity (look for a counter-model) and soundness (premise by premise). Name a fallacy only together with the step it breaks. If the argument can be repaired, give the repaired version and the extra premise it needs.

## Decisions

List the options, the criteria and their weights, the uncertain states and their probabilities. Use expected value where outcomes are commensurable, multi-criteria methods (weighted sum, OWA, fuzzy TOPSIS) where they are not, and show how the ranking moves when the weights or probabilities change. Recommend nothing the graph does not support; when two options are close, say which assumption separates them.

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

## Files

- `references/graph-spec.md`: node and edge types, value semantics, Mermaid conventions, JSON form. Read before the first graph.
- `references/formal-logic.md`: formalisation, valid and invalid forms, syllogisms, deontic and defeasible logic, argumentation, fallacies.
- `references/fuzzy-logic.md`: membership functions, t-norms, implications, rule bases, fuzzy quantifiers, intuitionistic and picture fuzzy sets.
- `references/causal-reasoning.md`: causal graphs, adjustment, designs, Bradford Hill, legal causation, root-cause analysis.
- `references/nlp-extraction.md`: turning text into propositions faithfully.
- `scripts/rgraph.py`: `check`, `explain`, `render`, `evaluate`, `template` for graph JSON (Python 3.8+, no dependencies).
- `assets/srg.schema.json`: JSON Schema of the graph format.
