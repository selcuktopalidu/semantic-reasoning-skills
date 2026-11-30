---
name: hospital-management
description: Evidence-based hospital management decisions shown as a semantic reasoning graph. Covers patient flow and bed capacity (Little's law, occupancy, Erlang C waits and boarding computed in code), length of stay and discharge timing, smoothing of elective demand, quality and safety (structure, process, outcome, incident analysis, checklists), nurse staffing and its link to outcomes, case-mix funding and cost per case, accreditation and patients' rights, and the evaluation of changes with interrupted time series or comparison wards and counter-measures of harm. Keeps managerial and clinical decisions apart, states model assumptions, puts clinicians' and patients' concerns in the graph as objections, and returns a recommendation with its confidence, the condition that would reverse it, a Mermaid graph and an account of how and why it follows. Use it for capacity, staffing, flow, quality-improvement and budget decisions in hospitals and clinics, even without a request for a graph. Not medical advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else; queueing calculations are easiest in code.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Hospital management

Hospital decisions trade money, time and safety, and the trade-offs are often hidden by averages. Work from demand by hour and day, compute what capacity and flow changes would do, keep safety measures beside efficiency measures, and let clinicians own anything that changes care. Hospital-specific methods are in `references/hospital-management.md`; shared management methods, including the queueing formulas, are in `references/management-methods.md`.

## Fix the frame first

The decision and its owner; the unit (ward, department, hospital); the period and data sources; what is managerial and what is clinical; the constraints (budget, staff, regulation, accreditation); the outcome that defines success and the harm measure that must not worsen.

## Method

1. **Demand and flow.** Arrivals by hour and weekday, admissions, length of stay, discharges by hour, boarding, cancellations; Little's law to check that the figures agree.
2. **Capacity arithmetic.** Occupancy, probability of waiting and mean wait for a bed or slot (Erlang C), with the model's assumptions as an `assumption` node; compare options (more beds, shorter stays, earlier discharge, smoothing electives) in code.
3. **Safety and quality.** Structure, process, outcome; incident data; staffing per patient and skill mix; risks that each option creates.
4. **Money.** Fixed, variable and step costs; staff needed to run new capacity; case-mix funding effects.
5. **Stakeholders.** Clinicians, nurses, patients, managers, payers, regulators; their concerns as objections.
6. **Choose.** Weigh options with explicit criteria; say which first step is cheapest and reversible.
7. **Evaluate.** Pre-specify the measure, a counter-measure of harm (readmissions, returns to the emergency department, incidents), and a design that survives seasonality and regression to the mean.

## Graph roles

Use `role`: `demand`, `capacity`, `flow`, `option`, `cost`, `safety`, `counter_metric`, `stakeholder`, `owner`. Calculations are `deduction.computation` steps with the formula in `formal`.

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

Managerial analysis, not medical advice: clinical changes need clinical owners and guidelines. Use aggregated, de-identified data; never expose individual patients or staff. Mark modelling assumptions and data you could not verify.

## Files

`references/hospital-management.md` (patient flow and beds, quality and safety, staffing, money, accreditation and rights, evaluation, ethics, checklist); `references/management-methods.md` (decision framing, stakeholders, evidence, measures and gaming, causal evaluation, queueing formulas, experiments, decision analysis, risk, people and data); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
