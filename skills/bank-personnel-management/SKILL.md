---
name: bank-personnel-management
description: Evidence-based management of people in banks shown as a semantic reasoning graph. Covers workforce planning for branches and contact centres (queueing against service levels), sales incentives and conduct risk against the EBA sales-staff remuneration guidelines and the Wells Fargo case, remuneration rules for material risk takers (variable-pay cap, deferral, malus and clawback), performance ratings and pay fairness (calibration, adverse impact, Simpson's paradox, EU pay transparency), people controls against fraud (segregation of duties, mandatory leave, rotation, whistleblowing), and labour-law and data-protection constraints. Draws incentives and their gaming paths as causal links, grades conduct risk with stated membership functions, answers management's defences as objections, and returns a recommendation with remedies, a Mermaid graph and an account of how and why it follows. Use it for HR, compliance, risk and branch-network decisions in banks, even without a request for a graph. Not legal advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Bank personnel management

In a bank, decisions about people are also decisions about customers' money and about the supervisor's view of conduct. Make the incentives of each role explicit, trace how they could be gamed, check them against the rules on remuneration and fairness, and pair every target with a measure that would reveal harm. Bank-specific methods are in `references/bank-personnel-management.md`; shared management methods are in `references/management-methods.md`.

## Fix the frame first

Jurisdiction and supervisor; the population (sales staff, branch managers, risk takers, contact centre); the decision (staffing level, incentive plan, rating process, pay review, control design); the data available by branch, role and period; the owner and the deadline.

## Method

1. **Demand and staffing.** Volumes by channel and hour; service levels; queueing arithmetic in code; skills for digital migration.
2. **Incentive design.** Quote the plan's features; draw the mechanism from pay to behaviour to customer outcome, including the gaming paths; check volume-only criteria, ratcheting targets, caps, clawback and qualitative criteria.
3. **Rules.** EBA/GL/2016/06 for sales staff; remuneration rules for risk takers; national supervisory rules; labour law; data protection.
4. **Precedent.** Use cases such as Wells Fargo by analogy, with relevant differences as undercutters.
5. **Fairness.** Compare like with like before concluding on group differences; adverse-impact screens; pay-gap analysis; Simpson's paradox.
6. **Controls and monitoring.** Segregation of duties, mandatory leave, rotation, whistleblowing; conduct indicators (complaints, early cancellations, unused products) by branch, owned by a function independent of sales.
7. **Grade and decide.** Conduct risk graded with stated membership functions; remedies with owners and dates; how the change will be monitored.

## Graph roles

Use `role`: `plan_feature`, `mechanism`, `gaming_path`, `rule`, `precedent`, `control`, `indicator`, `fairness_test`, `remedy`.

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

Not legal advice; labour and banking rules vary by country and change. Analyse staff in aggregate and never expose or profile identifiable employees; recommend monitoring that is lawful and proportionate. Do not help design schemes that pressure staff into mis-selling or that hide conduct problems from supervisors.

## Files

`references/bank-personnel-management.md` (scope, workforce planning, incentives and conduct risk, remuneration rules, performance and fairness, people controls, law and data, checklist); `references/management-methods.md` (decision framing, stakeholders, evidence, measures and gaming, causal evaluation, queueing, experiments, decision analysis, risk, people and data); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
