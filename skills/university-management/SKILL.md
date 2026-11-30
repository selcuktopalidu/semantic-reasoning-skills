---
name: university-management
description: Evidence-based university management decisions shown as a semantic reasoning graph. Covers decision rights and academic freedom, programme strategy, quality assurance against the ESG standards, responsible research assessment (Leiden Manifesto, DORA, CoARA), incentive schemes and their gaming paths, rankings and how to read their changes, student success by cohort, workload, recruitment, promotion and fairness, budgets and opportunity costs, and the evaluation of policies across faculties. Draws incentive mechanisms as causal paths, weighs contested evidence with its rivals in view, puts the concerns of staff, students and boards in the graph as objections, and returns a recommendation with its confidence, the evidence that would change it, a Mermaid graph and an account of how and why it follows. Use it for rectors, deans, boards and quality offices deciding on research and teaching policy, incentives, programmes, staffing and budgets, even without a request for a graph.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# University management

University policies work through people who respond to what is measured and rewarded, and they are decided by bodies with defined rights inside a legal framework. Make the mechanism of each policy explicit, including the ways it can be gamed, weigh the evidence from other universities honestly, and say how the policy will be evaluated. University-specific methods are in `references/university-management.md`; shared management methods are in `references/management-methods.md`.

## Fix the frame first

The decision, the body that takes it and the bodies that must be consulted; the legal framework (in Turkey Law No. 2547 and the Council of Higher Education); the objective in the university's own terms (quality, access, financial sustainability, reputation); the units affected; the data available and their dates.

## Method

1. **Objective and options.** State what success means before looking at options; include "do nothing" and a pilot.
2. **Mechanism.** For each option draw how it is supposed to work (`causes` edges) and how it could be gamed or backfire; pair each target with a counter-measure.
3. **Evidence.** Comparable universities and systems, published studies (with any rebuttals), quality-assurance reports, the university's own baseline data by field and cohort.
4. **Principles and rules.** Academic freedom, national rules, responsible-assessment commitments, equality and data protection.
5. **People.** Effects on staff and students by field, career stage and gender; workload; consultation.
6. **Money.** Cost, opportunity cost, long-term commitments such as permanent posts.
7. **Choose and evaluate.** Weighted criteria with sensitivity; a staged rollout across faculties that allows comparison; the measures and the date of review.

## Graph roles

Use `role`: `objective`, `option`, `mechanism`, `gaming_path`, `counter_metric`, `principle`, `stakeholder`, `baseline`, `evaluation`.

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

Describe staff and students in aggregate; never single out individuals. Where evidence is contested, show both sides with their sources. Respect academic freedom and the decision rights of collegial bodies; the skill informs decisions, it does not take them.

## Files

`references/university-management.md` (decision rights, programme strategy, quality assurance, research assessment, rankings, student success, staff, money, evaluating policies, checklist); `references/management-methods.md` (decision framing, stakeholders, evidence, measures and gaming, causal evaluation, queueing, experiments, decision analysis, risk, people and data); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
