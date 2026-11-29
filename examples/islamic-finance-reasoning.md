# Example: a "murabaha" car finance product under AAOIFI standards

Skill: `islamic-finance-reasoning` · Graph: [graphs/islamic-finance-reasoning.json](graphs/islamic-finance-reasoning.json)

## Question

A bank's "murabaha" car finance works like this: the customer chooses a car and the bank pays the dealer on the customer's behalf; the bank never takes title; the customer repays the price plus a 12 % mark-up in 36 instalments; late instalments incur 2 % per month, which the bank keeps as income. Is it compliant under AAOIFI standards?

## Answer

Not as structured, for two independent reasons. First, the bank never owns or possesses the car, so no murabaha sale takes place; in substance it lends money, and the mark-up becomes an increase on a loan, which is riba. Second, the late charge kept as income is an increase on a debt for delay; AAOIFI permits only an undertaking by the debtor to donate to charity. The product can be repaired: the bank (or the customer acting as its agent) buys the car, takes title and risk, and then sells it at a disclosed cost plus mark-up, and the late fee becomes a charity undertaking. This is an analysis against AAOIFI standards, not a fatwa; the product's Sharia board has the final word.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-islamic-finance-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is the product compliant under<br/>AAOIFI standards?"}
    F1["<b>F1</b> The bank never takes title to or<br/>possession of the car; it only<br/>pays the dealer for the customer<br/><i>p 0.95</i>"]
    F2["<b>F2</b> The customer repays the amount<br/>advanced plus a 12 % mark-up in 36<br/>instalments"]
    F3["<b>F3</b> Late instalments incur 2 % per<br/>month, booked as the bank's income"]
    R1[["<b>R1</b> In murabaha the seller must own<br/>and possess the asset, actually or<br/>constructively, and bear its risk<br/>before selling it"]]
    R2[["<b>R2</b> Any stipulated increase on a loan<br/>or a debt in return for time is<br/>riba"]]
    R3[["<b>R3</b> A debtor may undertake to donate a<br/>late-payment amount to charity; it<br/>may not become income of the<br/>creditor"]]
    R4[["<b>R4</b> Gain accompanies liability for<br/>loss (al-ghunm bi-l-ghurm)"]]
    I1(("Sub · v 0.95"))
    K1("<b>K1</b> No valid sale takes place: in<br/>substance the bank lends money for<br/>the car<br/><i>v 0.95</i>")
    I2(("MP · v 0.95"))
    K2("<b>K2</b> The 12 % mark-up is a stipulated<br/>increase on a loan, hence riba<br/><i>v 0.95</i>")
    I3(("Sub · v 1.00"))
    K3("<b>K3</b> The 2 % monthly late charge kept<br/>as income is riba<br/><i>v 0.95</i>")
    X1[/"<b>X1</b> Some boards allow compensation<br/>(ta'widh) for the creditor's<br/>actual loss from late payment<br/><i>μ 0.40</i>"\]
    F4["<b>F4</b> The charge here is a fixed 2 % a<br/>month kept as income, not limited<br/>to an actual, proven loss<br/><i>p 0.95</i>"]
    C1(["<b>C1</b> As structured, the product is not<br/>compliant under AAOIFI standards<br/><i>v 0.95</i>"])
    T1[\"<b>T1</b> Restructure: the bank buys the car<br/>(itself or through the customer as<br/>its agent), takes title and risk,<br/>then sells it at a disclosed cost …"/]
    T2[\"<b>T2</b> Replace the late fee with a<br/>charity undertaking under AAOIFI<br/>SS 3"/]
    G1("<b>G1</b> ? The governing Sharia board and<br/>its fatwa on this product")
    R1 --> I1
    R4 --> I1
    F1 --> I1
    I1 ==> K1
    K1 --> I2
    F2 --> I2
    R2 --> I2
    I2 ==> K2
    F3 --> I3
    R2 --> I3
    R3 --> I3
    I3 ==> K3
    X1 -.->|attacks| K3
    F4 -.->|attacks| X1
    K2 -->|supports| C1
    K3 -->|supports| C1
    T1 -->|cures| K1
    T2 -->|cures| K3
    G1 -->|authority to confirm| C1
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
    class F1,F2,F3,F4 fact
    class R1,R2,R3,R4 rule
    class I1,I2,I3 inference
    class K1,K2,K3 claim
    class X1 objection
    class C1 conclusion
    class T1,T2 action
    class G1 gap
    linkStyle 12,13 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-islamic-finance-reasoning -->

<!-- BEGIN GENERATED: check-islamic-finance-reasoning -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: As structured, the product is not compliant under AAOIFI standards | 0.95 | IN |
<!-- END GENERATED: check-islamic-finance-reasoning -->

## How and why

The analysis looks at substance before the label: who owns the car and who bears its risk. The ownership condition of murabaha (R1) is applied together with the maxim that gain accompanies liability for loss (R4); since the bank carries no ownership risk, its return can only be a return on money lent, and that classification is what brings the mark-up under the prohibition of riba (R2). The late charge is a separate line of argument with its own rules (R2 and AAOIFI SS 3, R3), so the conclusion is supported by two independent defects; this is why no single fact, changed on its own, would overturn it.

The graph also records a real difference of views rather than hiding it: some boards accept compensation for the creditor's actual loss from late payment (X1). That position does not save this product, because its charge is a fixed 2 % a month kept as income and not tied to any proven loss (F4). The late-fee fact carries the largest share of the conclusion's support, since it alone supports one of the two lines.

<!-- BEGIN GENERATED: xai-islamic-finance-reasoning -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.95, against 0.00 with no premise established; Shapley values):
  - F3 +0.62 — Late instalments incur 2 % per month, booked as the bank's income
  - F1 +0.18 — The bank never takes title to or possession of the car; it only pays the dealer for the customer
  - F2 +0.18 — The customer repays the amount advanced plus a 12 % mark-up in 36 instalments
  - X1 -0.07 — Some boards allow compensation (ta'widh) for the creditor's actual loss from late payment
  - F4 +0.05 — The charge here is a fixed 2 % a month kept as income, not limited to an actual, proven loss

**Why this conclusion and not the alternative (contrast).**
- C1 (0.95) rather than objection X1 (0.05) against K3: it is answered by F4.

**Smallest change that would flip it (counterfactual).**
- No single premise, changed on its own, would overturn C1: it rests on independent lines of support or on background rules only.
<!-- END GENERATED: xai-islamic-finance-reasoning -->
