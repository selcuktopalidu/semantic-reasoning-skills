# Example: what does a positive screening test mean?

Skill: `medical-reasoning` · Graph: [graphs/medical-reasoning.json](graphs/medical-reasoning.json)

## Question

A screening test for disease D has sensitivity 90 % and specificity 95 %. One in 100 people in the screened population has D. A person tests positive. How likely is it that they have D, and what should happen next?

## Answer

About 15 %. The positive likelihood ratio is 0.90 / 0.05 = 18; applied to a 1 % base rate it gives post-test odds of 0.18, a probability of 15.4 %. So most people who test positive in this setting do not have D. The right next step is a confirmatory diagnostic test before any diagnosis or treatment, and the result should be explained in absolute numbers: of 100 people who test positive here, about 15 have the disease. (Educational example; decisions belong with the person's clinician.)

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-medical-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> How likely is D after a positive<br/>screen, and what next?"}
    F1["<b>F1</b> Prevalence of D in the screened<br/>population is 1 %"]
    F2["<b>F2</b> The test has sensitivity 90 % and<br/>specificity 95 %"]
    E1[/"<b>E1</b> This person's screening result is<br/>positive"/]
    A1>"<b>A1</b> The published accuracy holds in<br/>this setting and for this person<br/><i>p 0.90</i>"]
    D1[\"<b>D1</b> Positive likelihood ratio LR+ =<br/>sensitivity / (1 − specificity)"\]
    R1[["<b>R1</b> Bayes' theorem in odds form:<br/>post-test odds = pre-test odds ×<br/>LR"]]
    R2[["<b>R2</b> Between the testing and the<br/>treatment threshold, test further<br/>before treating"]]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> LR+ = 18<br/><i>v 1.00</i>")
    I2(("Calc · v 0.90"))
    C1(["<b>C1</b> After one positive result the<br/>probability of D is about 15 %<br/><i>v 0.90</i>"])
    I3(("DMP · s 0.90 · v 0.90"))
    C2(["<b>C2</b> Arrange a confirmatory diagnostic<br/>test before any diagnosis or<br/>treatment<br/><i>v 0.90</i>"])
    I0(("Stat · s 0.20 · v 0.00"))
    K2("<b>K2</b> The person has D with a<br/>probability of 90 %<br/><i>v 0.00</i>")
    X1[/"<b>X1</b> This confuses P(positive / D) with<br/>P(D / positive) and ignores the 1<br/>% base rate (base-rate fallacy)"\]
    H1{{"<b>H1</b> The person has D<br/><i>prior 0.01</i>"}}
    G1("<b>G1</b> ? Symptoms, family history or<br/>other risk factors would raise the<br/>prior and with it the post-test<br/>probability")
    T1[\"<b>T1</b> Explain the result in absolute<br/>numbers: of 100 people who test<br/>positive here, about 15 have D"/]
    F2 --> I1
    D1 --> I1
    I1 ==> K1
    F1 --> I2
    K1 --> I2
    R1 --> I2
    E1 --> I2
    A1 --> I2
    I2 ==> C1
    C1 --> I3
    R2 --> I3
    I3 ==> C2
    F2 --> I0
    I0 ==> K2
    X1 -.->|undercuts| I0
    K2 -.-|contradicts| C1
    E1 -->|for LR 18| H1
    H1 -->|quantified by| C1
    G1 -->|would change the prior| I2
    T1 -->|with| C2
    C1 -.->|answers| Q1
    C2 -.->|answers| Q1
    classDef question fill:#fffbe6,stroke:#b59f00,color:#1a1a1a
    classDef fact fill:#e8f1fb,stroke:#2f6db5,color:#1a1a1a
    classDef evidence fill:#eaf7ee,stroke:#2e8b57,color:#1a1a1a
    classDef definition fill:#f3ecfa,stroke:#7b4fb0,color:#1a1a1a
    classDef rule fill:#f3ecfa,stroke:#7b4fb0,color:#1a1a1a
    classDef assumption fill:#fff4dc,stroke:#c98a00,color:#1a1a1a
    classDef hypothesis fill:#fdf0e6,stroke:#d2691e,color:#1a1a1a
    classDef claim fill:#f4f4f4,stroke:#555555,color:#1a1a1a
    classDef inference fill:#ffffff,stroke:#333333,color:#1a1a1a
    classDef objection fill:#fdecea,stroke:#c0392b,color:#1a1a1a
    classDef conclusion fill:#e6f4ea,stroke:#1e7e34,color:#1a1a1a,stroke-width:2px
    classDef gap fill:#ffffff,stroke:#999999,color:#1a1a1a,stroke-dasharray:5 5
    classDef entity fill:#eef6f6,stroke:#3a8c8c,color:#1a1a1a
    classDef action fill:#eef0fb,stroke:#3d4db7,color:#1a1a1a
    classDef source fill:#f7f7f2,stroke:#8a8a5c,color:#1a1a1a
    class Q1 question
    class F1,F2 fact
    class E1 evidence
    class A1 assumption
    class D1 definition
    class R1,R2 rule
    class I1,I2,I3,I0 inference
    class K1,K2 claim
    class C1,C2 conclusion
    class X1 objection
    class H1 hypothesis
    class G1 gap
    class T1 action
    linkStyle 14,15 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-medical-reasoning -->

<!-- BEGIN GENERATED: check-medical-reasoning -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: After one positive result the probability of D is about 15 % | 0.90 | IN |
| C2: Arrange a confirmatory diagnostic test before any diagnosis or treatment | 0.90 | IN |

| hypothesis | prior | posterior |
|---|---|---|
| H1: The person has D | 0.01 | 0.154 |
<!-- END GENERATED: check-medical-reasoning -->

## How and why

Two steps are pure computation, which is why they are marked deductive: the likelihood ratio follows from its definition, and Bayes' rule in odds form is exact given its inputs. The only thing between those numbers and the answer is the assumption that the published accuracy holds for this person in this setting (A1, 0.9), and that assumption is also the most fragile premise: it would take a smaller change there than anywhere else to undermine the conclusion. The tool computes the same posterior independently through the evidence edge into H1 (prior 0.01, LR 18, posterior 0.154).

The graph keeps the common misreading in view on purpose. Reading the 90 % sensitivity as the probability of disease (K2) is the rival answer, and it fails because it swaps P(positive | D) for P(D | positive) and drops the base rate. The decision step is defeasible: 15 % sits between the level at which D could be ignored and the level at which one would treat on this result alone, the zone where the threshold model calls for further testing. The counterfactual makes the dependence on the base rate concrete: the same positive result would reach 50 % only if the prior were at least 5.3 %, which is why symptoms or family history (G1) matter so much.

<!-- BEGIN GENERATED: xai-medical-reasoning -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.90, against 0.00 with no premise established; Shapley values):
  - F1 +0.23 — Prevalence of D in the screened population is 1 %
  - F2 +0.23 — The test has sensitivity 90 % and specificity 95 %
  - E1 +0.23 — This person's screening result is positive
  - A1 +0.23 — The published accuracy holds in this setting and for this person
- C2 (0.90, against 0.00 with no premise established; Shapley values):
  - F1 +0.23 — Prevalence of D in the screened population is 1 %
  - F2 +0.23 — The test has sensitivity 90 % and specificity 95 %
  - E1 +0.23 — This person's screening result is positive
  - A1 +0.23 — The published accuracy holds in this setting and for this person

**Why this conclusion and not the alternative (contrast).**
- C1 (0.90) rather than K2 (0.00), which it contradicts.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if A1 falls below 0.50 (now 0.90; a change of 0.40).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if E1 falls below 0.50 (now 1.00; a change of 0.50).
- H1 would reach a posterior of 0.50 with a prior of 0.053 (now 0.010).
- C2 would no longer be accepted if A1 falls below 0.50 (now 0.90; a change of 0.40).
- C2 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if E1 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-medical-reasoning -->
