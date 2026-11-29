# Clinical reasoning reference

## Contents
1. Test accuracy and Bayes at the bedside
2. Reading likelihood ratios
3. Thresholds: when to test, when to treat
4. Generating a differential
5. Evidence appraisal and GRADE
6. Effect measures
7. Etiology, screening and observational traps
8. Cognitive biases in diagnosis
9. General red flags
10. Medication safety
11. Graph pattern

## 1. Test accuracy and Bayes at the bedside

| quantity | definition |
|---|---|
| sensitivity | P(test + \| disease) |
| specificity | P(test − \| no disease) |
| LR+ | sensitivity / (1 − specificity) |
| LR− | (1 − sensitivity) / specificity |
| PPV, NPV | depend on prevalence; never transfer them between settings |
| odds | p / (1 − p); probability = odds / (1 + odds) |

Post-test odds = pre-test odds × LR.

Worked example: prevalence 1 %, sensitivity 90 %, specificity 95 %. LR+ = 0.90 / 0.05 = 18. Pre-test odds = 0.01 / 0.99 ≈ 0.0101. Post-test odds ≈ 0.182, so the probability of disease after a positive result is ≈ 15 % (exactly 0.009 / 0.0585 = 0.154). Most positives are false positives because the condition is rare: this is base-rate neglect in reverse.

Serial tests: multiplying LRs assumes conditional independence given disease status. Two tests that measure the same thing (two imaging modalities of the same lesion, two antibody assays) are correlated; their combined LR is smaller than the product. Say so, and prefer published combined accuracy where it exists.

SpPin / SnNout (a highly specific test, when positive, rules in; a highly sensitive test, when negative, rules out) are rules of thumb that fail when the other property is poor; check the LR instead.

## 2. Reading likelihood ratios

| LR | effect on probability |
|---|---|
| above 10 or below 0.1 | large, often decisive |
| 5–10 or 0.1–0.2 | moderate |
| 2–5 or 0.2–0.5 | small, sometimes important |
| 1–2 or 0.5–1 | minimal |

Rule of thumb (McGee) for pre-test probabilities between 10 % and 90 %: LR 2, 5 and 10 raise the probability by about 15, 30 and 45 percentage points; LR 0.5, 0.2 and 0.1 lower it by about the same amounts.

## 3. Thresholds (Pauker and Kassirer)

Below the testing threshold, the disease is unlikely enough that neither testing nor treating is worth it; above the treatment threshold, treat without further testing; in between, test. The thresholds move with the harms and benefits of the treatment and the risks and costs of the test. A test whose possible results cannot move the probability across a threshold should not change management.

## 4. Generating a differential

- Start from a precise problem representation with semantic qualifiers (acute vs chronic, unilateral vs bilateral, constant vs intermittent, localised vs diffuse) and match it against illness scripts (typical patient, time course, key features).
- Organise by anatomy, by physiology or by a mnemonic; one common version of VINDICATE: vascular, infectious, neoplastic, degenerative or drug-related, iatrogenic or idiopathic, congenital, autoimmune or allergic, traumatic, endocrine or metabolic.
- Always add the can't-miss conditions for the presenting problem, even when the prior is low, because the cost of missing them is high.
- Base rates: use the prevalence in the setting and population at hand; state the source or call it an estimate.

## 5. Evidence appraisal and GRADE

PICO: population, intervention or exposure, comparison, outcome (and time frame).

Typical strength of design for questions about treatment effects: systematic reviews of randomised trials, randomised trials, cohort studies, case-control studies, case series, expert opinion. Design is a starting point, not a verdict.

GRADE certainty (high, moderate, low, very low): evidence from randomised trials starts high, observational evidence starts low. Rate down for risk of bias, inconsistency, indirectness, imprecision and publication bias; rate observational evidence up for a large effect, a dose–response gradient, or when all plausible confounding would have reduced the observed effect.

Prefer patient-important outcomes (death, stroke, function, quality of life) over surrogates (a lab value), and check applicability to the person in question.

## 6. Effect measures

Absolute risk reduction ARR = risk(control) − risk(treated); relative risk reduction RRR = ARR / risk(control); number needed to treat NNT = 1 / ARR (round up). Example: risk 10 % → 7 % gives ARR 3 %, RRR 30 %, NNT ≈ 34. Report harms the same way (NNH). Relative effects alone exaggerate benefit for low-risk people.

## 7. Etiology, screening and observational traps

Etiology: apply the Bradford Hill considerations with an explicit confounder graph (see causal-reasoning.md). Watch for confounding by indication (sicker patients get the treatment), reverse causation, immortal-time bias and healthy-user effects.

Screening: lead-time bias (earlier diagnosis lengthens apparent survival without changing death), length-time bias (slow disease is over-represented), overdiagnosis (detecting disease that would never have caused harm). Judge screening by mortality and harms in trials.

## 8. Cognitive biases in diagnosis

Anchoring and adjustment; premature closure; availability (recent or memorable cases); confirmation bias; representativeness (ignoring atypical presentations); base-rate neglect; diagnostic momentum (a label passed along unchallenged); framing; overconfidence. Countermeasures: a deliberate "what else?", listing what does not fit, a diagnostic time-out, and checking the can't-miss list.

## 9. General red flags (seek urgent care)

Chest pain or pressure, especially with breathlessness, sweating, nausea or fainting; signs of stroke (face drooping, arm or leg weakness, speech difficulty, sudden loss of vision or balance); severe breathing difficulty; signs of anaphylaxis (swelling of lips or throat, wheeze, widespread rash with faintness); heavy bleeding; sudden severe headache; new confusion or reduced consciousness; seizure; severe abdominal pain with a rigid abdomen; high fever with a stiff neck or a non-blanching rash; thoughts of suicide or self-harm. Local emergency numbers and crisis lines differ by country.

## 10. Medication safety

Verify every dose, interval, maximum, route, interaction, contraindication, pregnancy and lactation category, and renal or hepatic adjustment in an authoritative current source during the session. Children's doses depend on weight and the specific product. Without a verified source, describe what to check and who to ask (pharmacist, prescriber), not a number.

## 11. Graph pattern

Question → problem representation (fact) → hypothesis group (differential, with priors and their sources) → findings and test results as evidence with LRs or likelihoods → posteriors (computed) → claim about the most probable and the most dangerous diagnosis → management step (method `decision.expected_utility` or a guideline rule) → actions and safety-net → gaps (missing history, examination or tests). Biases and alternative diagnoses appear as objections.
