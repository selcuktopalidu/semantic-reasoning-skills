---
name: startup-management
description: Evidence-based startup decisions shown as a semantic reasoning graph. Computes cash, burn and runway, unit economics by segment and channel (CAC, ARPA, gross margin, churn, LTV, payback, LTV to CAC) and cohort retention in code; frames strategy as hypotheses to test with pre-set criteria and Bayesian updating; supports pivot-or-persevere, focus, fundraising and cost-cutting decisions; checks dilution and the cap table, team equity and vesting; and flags vanity metrics, unpayable acquisition costs, concentration and runways shorter than the next milestone. Treats rules of thumb as defeasible, answers small-sample doubts with sensitivity calculations, and returns a recommendation with its confidence, the evidence that would reverse it, a Mermaid graph and an account of how and why it follows. Use it for founders, boards, accelerators and investors weighing product, market, hiring and funding decisions, even without a request for a graph. Not investment advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else; unit economics are easiest in code.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Startup management

Young companies die of running out of cash before they learn what works. Put the arithmetic first (runway, unit economics by segment, retention by cohort), treat the strategy as a set of hypotheses, and make each decision buy the most information about the riskiest assumption for the least runway. Startup-specific methods are in `references/startup-management.md`; shared management methods are in `references/management-methods.md`.

## Fix the frame first

Stage (problem–solution fit, product–market fit, scale); the decision and its deadline; cash, burn and the next funding milestone; the data available, its period and sample sizes; the founders' constraints and goals.

## Method

1. **Cash.** Net burn, runway, the date the plan needs new money or cuts, with a buffer for fundraising time.
2. **Unit economics by segment.** CAC (fully loaded), ARPA, gross margin, churn, LTV, payback, LTV ÷ CAC, each with its sample; compute in code.
3. **Retention.** Cohort curves; whether they flatten; what customers who stay have in common.
4. **Riskiest assumption.** Name it; design the cheapest test with a decision threshold set in advance; update with the result.
5. **Options.** Persevere, focus on a segment, pivot one element, raise, cut; compute each option's effect on runway and on the riskiest assumption.
6. **Funding and dilution.** Instruments, terms, fully diluted ownership, outcomes at low, middle and high exits.
7. **Doubts.** Small samples, seasonality, one large customer: answer each with a sensitivity calculation or concede it.
8. **Decide.** The recommendation, its confidence, the evidence that would reverse it, owners and dates.

## Graph roles

Use `role`: `cash`, `segment`, `cohort`, `metric`, `assumption_to_test`, `experiment`, `option`, `funding`, `counter_metric`. Rules of thumb (an LTV ÷ CAC of about 3) are defeasible `rule` nodes, never strict ones.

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

Not investment, legal or tax advice; no valuation promises. Keep customer and employee data aggregated. Say when figures are too thin to support a decision, and what to measure first.

## Files

`references/startup-management.md` (stage, cash and runway, unit economics, cohorts and product–market fit, experiments, pivot or persevere, funding and dilution, team and governance, red flags, checklist); `references/management-methods.md` (decision framing, stakeholders, evidence, measures and gaming, causal evaluation, queueing, experiments, decision analysis, risk, people and data); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
