---
name: persona-analysis
description: Evidence-based persona analysis shown as a semantic reasoning graph. Builds or audits user personas from interviews, observation, surveys, analytics and support logs, ties every persona attribute to evidence with counts, labels narrative details as illustrative, avoids demographic stereotypes, and computes fuzzy memberships so that each user belongs to personas to a degree, with coverage, distinctiveness, coherence (a persona hiding two groups), stability and actionability checks. Flags personas built on assumption, too few interviews and sampling bias as objections, keeps unsupported personas as gaps, and returns a verdict on which personas stand, which should be split or merged and which should be dropped until evidence exists, with a research plan, a Mermaid graph and an account of how and why the verdict follows. Use it for product, service and public-sector design, marketing segments, digital services and educational platforms, even without a request for a graph.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else; clustering and memberships are easiest in code.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Persona analysis

A persona is a claim about real users, and it deserves the treatment any claim gets: evidence for each attribute, an estimate of how many users it describes, and a test of whether it changes design decisions. Build personas from goals and behaviour, size them with data, let users belong to them by degree, and say plainly which personas the evidence does not support. Methods are in `references/persona-analysis.md`; shared management methods are in `references/management-methods.md`.

## Fix the frame first

The product or service and the decisions the personas will inform; the user population; the evidence available (interviews, observation, surveys, analytics, logs) with sample sizes and dates; existing personas and where they came from; privacy constraints.

## Method

1. **Inventory the evidence.** Sources, sample sizes, periods, how participants were recruited.
2. **Group by goals and behaviour.** From qualitative themes and behavioural variables; cluster in code where data allow, and interpret clusters with qualitative evidence.
3. **Write each persona as claims.** Goals, context, tasks, frustrations, distinguishing behaviour; each attribute with its evidence and counts; illustrative details labelled as such.
4. **Memberships.** Fuzzy memberships of users in personas; coverage at a stated threshold; the share of users no persona describes well.
5. **Validate.** Distinctiveness, internal coherence (bimodal behaviour inside one persona), stability across samples, actionability, prediction for new users.
6. **Challenge.** Small samples, recruitment bias, assumptions dressed as findings, stereotypes, missing groups the service must serve.
7. **Verdict and plan.** Keep, split, merge or drop each persona; research to close the gaps; when to update.

## Graph roles

Use `role`: `persona`, `attribute`, `source`, `cluster`, `membership`, `coverage`, `illustrative`, `research_action`. Memberships and coverage are computations; personas without evidence are gaps, not conclusions.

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

Use aggregated or pseudonymised data with a lawful basis; never make a persona traceable to an identifiable person, and quote participants only with consent. Do not build personas on protected characteristics unless the design requires it and the evidence shows it.

## Files

`references/persona-analysis.md` (purpose, sources and sample sizes, building personas, evidence discipline, fuzzy membership, validation, failure modes, ethics, checklist); `references/management-methods.md` (decision framing, stakeholders, evidence, measures and gaming, causal evaluation, queueing, experiments, decision analysis, risk, people and data); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
