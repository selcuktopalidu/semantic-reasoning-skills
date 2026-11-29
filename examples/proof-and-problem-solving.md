# Example: the square root of 2 is irrational

Skill: `proof-and-problem-solving` · Graph: [graphs/proof-and-problem-solving.json](graphs/proof-and-problem-solving.json)

## Question

Prove that √2 is irrational.

## Answer

Suppose √2 = p/q with integers p, q, q ≠ 0, in lowest terms. Squaring gives p² = 2q², so p² is even and therefore p is even, p = 2m. Then 4m² = 2q², so q² = 2m² and q is even as well. Now 2 divides both p and q, contradicting gcd(p, q) = 1. Hence √2 is not rational. The lemma used twice, "if n² is even then n is even", follows by contraposition from (2k + 1)² = 2(2k² + 2k) + 1.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-proof-and-problem-solving -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is √2 irrational?"}
    D1[\"<b>D1</b> x is rational if x = p/q for<br/>integers p, q with q ≠ 0"\]
    R1[["<b>R1</b> Every rational number can be<br/>written as p/q in lowest terms,<br/>gcd(p, q) = 1"]]
    F1["<b>F1</b> For every integer k, (2k + 1)² =<br/>2(2k² + 2k) + 1, which is odd"]
    I0(("CP · v 1.00"))
    L1("<b>L1</b> For every integer n: if n² is<br/>even, then n is even<br/><i>v 1.00</i>")
    A1>"<b>A1</b> Suppose √2 = p/q with integers p,<br/>q, q ≠ 0 and gcd(p, q) = 1"]
    I1(("Alg · v 1.00"))
    K1("<b>K1</b> p² = 2q², so p² is even<br/><i>v 1.00</i>")
    I2(("MP · v 1.00"))
    K2("<b>K2</b> p is even: p = 2m for some integer<br/>m<br/><i>v 1.00</i>")
    I3(("MP · v 1.00"))
    K3("<b>K3</b> q is even<br/><i>v 1.00</i>")
    I4(("Def · v 1.00"))
    K4("<b>K4</b> 2 divides both p and q,<br/>contradicting gcd(p, q) = 1<br/><i>v 1.00</i>")
    X1[/"<b>X1</b> Why may p/q be taken in lowest<br/>terms?"\]
    I5(("RAA · v 1.00"))
    C1(["<b>C1</b> √2 is irrational<br/><i>v 1.00</i>"])
    F1 --> I0
    I0 ==> L1
    A1 --> I1
    I1 ==> K1
    K1 --> I2
    L1 --> I2
    I2 ==> K2
    K2 --> I3
    L1 --> I3
    I3 ==> K3
    K2 --> I4
    K3 --> I4
    A1 --> I4
    I4 ==> K4
    X1 -.->|undercuts| I4
    R1 -.->|attacks| X1
    K4 --> I5
    D1 --> I5
    I5 ==> C1
    C1 -.->|answers| Q1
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
    class D1 definition
    class R1 rule
    class F1 fact
    class I0,I1,I2,I3,I4,I5 inference
    class L1,K1,K2,K3,K4 claim
    class A1 assumption
    class X1 objection
    class C1 conclusion
    linkStyle 14,15 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-proof-and-problem-solving -->

<!-- BEGIN GENERATED: check-proof-and-problem-solving -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: √2 is irrational | 1.00 | IN |
<!-- END GENERATED: check-proof-and-problem-solving -->

## How and why

The goal has the form ¬(√2 ∈ ℚ), so the natural strategy is reductio: assume the negation and derive a contradiction. Each step carries its warrant. Squaring is safe because q ≠ 0. The parity lemma is proved separately by contraposition because "n odd ⇒ n² odd" is a one-line computation, whereas the direct form is not. The lowest-terms assumption is the step a careful reader questions (X1), and the graph answers it explicitly: every fraction can be reduced by dividing by the greatest common divisor (R1).

Because this is pure mathematics, every node has value 1 and the explanation is structural rather than probabilistic: the attribution shows which premises the derivation actually depends on, including the hypothesis of the reductio, which the derivation uses and the last step discharges. The checker confirms there is no circularity and no step without a justification.

<!-- BEGIN GENERATED: xai-proof-and-problem-solving -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (1.00, against 0.00 with no premise established; Shapley values):
  - F1 +0.50 — For every integer k, (2k + 1)² = 2(2k² + 2k) + 1, which is odd
  - A1 +0.50 — Suppose √2 = p/q with integers p, q, q ≠ 0 and gcd(p, q) = 1

**Why this conclusion and not the alternative (contrast).**
- C1 (1.00) rather than objection X1 (0.00) against I4: it is answered by R1.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if A1 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-proof-and-problem-solving -->
