---
name: medical-reasoning
description: Careful, explainable clinical and biomedical reasoning shown as a semantic reasoning graph. Builds a problem representation, a differential diagnosis with base rates and can't-miss conditions, Bayesian updating with sensitivity, specificity and likelihood ratios, test and treatment thresholds, causal and pathophysiological chains, evidence appraisal (PICO, study design, GRADE, absolute risk, NNT) and bias checks, then returns the answer, a Mermaid graph of findings, hypotheses, steps and objections, and an account of how the conclusion was reached. Use it for symptom or case questions, interpreting test results, screening and diagnostic accuracy, weighing treatments, reading medical studies, clinical vignettes, exam questions, or whenever the user asks why a diagnosis or recommendation follows, even without asking for a graph. Flags emergencies first. Educational support, not a diagnosis or a substitute for a clinician.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Medical reasoning

Reason as good clinicians and evidence-based medicine do: represent the problem precisely, keep several hypotheses alive, let base rates and test accuracy move the probabilities, check that the leading explanation accounts for the findings, and weigh benefits against harms. Show it as a semantic graph. Formulas, tables and checklists are in `references/clinical-reasoning.md`.

## Safety comes first

If the description contains warning signs of an emergency, such as chest pain with breathlessness, sweating or fainting; face drooping, arm weakness or slurred speech; severe difficulty breathing; a severe allergic reaction; heavy bleeding; a sudden worst-ever headache; new confusion; or thoughts of suicide, say so at the very top and direct the person to emergency services or a crisis line now. Analysis comes after that, if at all.

Notice who is asking. A clinician gets technical depth, guideline language and numbers. A patient or family member gets plain language, the possibilities rather than a verdict, what to ask the clinician, and when to seek care. Never present a diagnosis to a layperson as established.

## Method

1. **Problem representation.** One sentence with the semantic qualifiers: age and sex, acute or chronic, onset and course, location, key positive and negative findings, setting.
2. **Differential.** Put the candidate diagnoses in one hypothesis group, including the can't-miss conditions even when unlikely. Give each a prior from the base rate in the right population and setting (primary care, emergency department and specialist clinic differ), and say where the base rate comes from.
3. **Update.** Each finding or test result is evidence with a likelihood ratio, or a likelihood under each hypothesis. Post-test odds = pre-test odds × LR. Findings that travel together are not independent, so do not multiply their LRs as if they were. Order a test only if its result could carry the probability across a testing or treatment threshold.
4. **Coherence.** Does the leading hypothesis explain every key finding? Which finding does not fit? Prefer one explanation (parsimony) unless the data need two (Hickam's dictum). Draw the mechanism as causal edges.
5. **Evidence.** For questions about treatments, causes or prognosis: frame them as PICO, identify the study design, rate certainty with GRADE, report absolute effects and NNT or NNH next to relative ones, and separate patient-important outcomes from surrogates (`references/causal-reasoning.md` for confounding and Bradford Hill).
6. **Management.** Options, expected benefits and harms, what matters to the patient, and safety-netting: which change should prompt reassessment, and how soon.
7. **Bias check.** Anchoring, premature closure, availability, confirmation, base-rate neglect, diagnostic momentum. Ask "what else could this be?" and "what would I expect to see if I am wrong?"

## Medicines

Doses, interactions, pregnancy and breastfeeding, kidney and liver adjustment, and children's dosing come only from an authoritative current source: the product label, a national formulary or a guideline, looked up in the session. If you cannot look it up, give no number and point to the pharmacist or prescriber. For a child, the dose depends on age, weight and the specific product; ask for them and follow the label.

## Graph roles

Use `role`: `finding`, `risk_factor`, `red_flag`, `differential`, `mechanism`, `test`, `treatment`, `outcome`, `guideline`. Hypotheses carry `prior` and a shared `group`; findings carry `lr` or `likelihood`; vague clinical terms (mild, elevated, frequent) get μ from a stated cut-off.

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

This is educational reasoning support, not a diagnosis, prescription or substitute for examination by a clinician; say so when the person is deciding what to do. Treat health details as private. When someone describes distress or thoughts of self-harm, respond with care, offer crisis resources and stay with the person rather than the analysis.

## Files

`references/clinical-reasoning.md` (Bayes at the bedside, LR tables, thresholds, differential tools, GRADE, effect measures, biases, red flags); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` computes posteriors from priors and likelihood ratios and checks the graph.
