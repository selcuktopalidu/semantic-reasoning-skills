---
name: swot-analysis
description: Evidence-based SWOT analysis shown as a semantic reasoning graph. Fixes the objective first, requires a source and date for every strength, weakness, opportunity and threat, applies an explicit internal-or-external test that moves misplaced items, judges strengths against rivals with the VRIO test, scans the environment with PESTEL and industry forces, grades importance and likelihood with fuzzy degrees kept apart from doubts about evidence, and turns the analysis into SO, ST, WO and WT strategies with the TOWS matrix, each citing the items it combines. Ranks strategies with weighted criteria or fuzzy TOPSIS and reports how sensitive the ranking is. Unsupported items stay visible as gaps and stakeholders' doubts as objections; the result is a recommendation with its confidence, a Mermaid graph and an account of how and why it follows. Use it for strategy work by companies, universities, hospitals, public bodies, programmes and projects, even without a request for a graph.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# SWOT analysis

Most SWOTs are lists of opinions that nobody uses afterwards. This one is an argument: each item is a sourced proposition about a stated objective, each is classified by an explicit test, the important ones are weighed, and the strategies cite the items they combine. SWOT methods are in `references/swot-analysis.md`; shared management methods are in `references/management-methods.md`.

## Fix the frame first

The organisation or unit; the objective the analysis serves (without it, nothing is a strength or a weakness); the rivals and the market it is compared with; the time horizon; the sources available and their dates.

## Method

1. **Collect candidate items** from documents, data, interviews and the user's list, each as one proposition with a source and date.
2. **Classify.** Internal if it would not exist without the organisation, external otherwise; move misplaced items and say so.
3. **Test strengths and weaknesses** against rivals and the objective (VRIO: valuable, rare, hard to imitate, organised to exploit).
4. **Scan the environment** with PESTEL and the forces acting on the industry; give each opportunity and threat a likelihood and horizon.
5. **Weigh.** Importance for the objective as a fuzzy degree, doubtful evidence as a probability; keep the few items that carry the analysis.
6. **Generate strategies** with the TOWS matrix (SO, ST, WO, WT), each citing its items.
7. **Choose.** Feasibility, cost, time, risk and fit; weighted criteria or fuzzy TOPSIS; sensitivity of the ranking.
8. **Recommend** with the evidence that would change the choice, owners and next steps.

## Graph roles

Use `role`: `objective`, `strength`, `weakness`, `opportunity`, `threat`, `misclassified`, `strategy`, `criterion`. Strategies are claims supported by steps whose premises are the paired items.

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

A SWOT supports a decision; it does not make it. Label hypothetical or illustrative figures as such, and do not present market data you could not verify as fact. Describe competitors fairly, on evidence.

## Files

`references/swot-analysis.md` (purpose, failure modes, internal and external factors, evidence and classification rules, weighting, TOWS, choosing among strategies, checklist); `references/management-methods.md` (decision framing, stakeholders, evidence, measures and gaming, causal evaluation, queueing, experiments, decision analysis, risk, people and data); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
