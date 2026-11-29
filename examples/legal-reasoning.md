# Example: withdrawal from an online purchase of an engraved watch

Skill: `legal-reasoning` · Graph: [graphs/legal-reasoning.json](graphs/legal-reasoning.json)

## Question

A consumer in an EU member state bought a watch online, had her initials engraved on it, received it 10 days ago, and now wants to withdraw from the contract without giving a reason. Can she?

## Answer

Probably not under the statutory right of withdrawal. She meets every condition of the general 14-day right (art. 9 of Directive 2011/83/EU) and is still inside the period, but art. 16(c) excludes goods that are clearly personalised, and a watch engraved with her initials at her request is a paradigm case. Two routes remain open and are worth checking: the seller's own return policy, which may be more generous than the law, and the remedies for defective goods, which do not depend on withdrawal. Supported to degree 0.90; check the national provision that transposes art. 16(c).

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-legal-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Can she withdraw from the contract<br/>without giving a reason?"}
    R1[["<b>R1</b> A consumer may withdraw from a<br/>distance contract within 14 days<br/>without giving any reason"]]
    R2[["<b>R2</b> For sales contracts the period<br/>runs from the day the consumer<br/>acquires physical possession of<br/>the goods"]]
    R3[["<b>R3</b> The right of withdrawal does not<br/>apply to goods made to the<br/>consumer's specifications or<br/>clearly personalised"]]
    D1[\"<b>D1</b> Clearly personalised: μ = 1 for<br/>goods altered at the buyer's<br/>individual request so that they<br/>cannot be resold as they are …"\]
    F1["<b>F1</b> The watch was bought from a trader<br/>through an online shop (a distance<br/>contract)<br/><i>p 0.95</i>"]
    F2["<b>F2</b> The buyer acted for private<br/>purposes (a consumer)<br/><i>p 0.90</i>"]
    F3["<b>F3</b> She received the watch 10 days ago<br/><i>p 0.95</i>"]
    F4["<b>F4</b> The watch was engraved with her<br/>initials at her request<br/><i>p 0.95</i>"]
    I1(("Sub · v 0.95"))
    K1("<b>K1</b> She is within the 14-day<br/>withdrawal period<br/><i>v 0.95</i>")
    I2(("DMP · s 0.95 · v 0.10"))
    K2("<b>K2</b> She has a statutory right to<br/>withdraw<br/><i>v 0.10</i>")
    I3(("Sub · s 0.90 · v 0.90"))
    K3("<b>K3</b> The engraved watch is clearly<br/>personalised<br/><i>v 0.90</i>")
    I4(("MP · v 0.90"))
    X1[/"<b>X1</b> Art. 16(c) excludes the right for<br/>this watch<br/><i>v 0.90</i>"\]
    I5(("MP · v 0.90"))
    C1(["<b>C1</b> She cannot rely on the statutory<br/>right of withdrawal for the<br/>engraved watch<br/><i>v 0.90</i>"])
    G1("<b>G1</b> ? Is the watch defective? Remedies<br/>for lack of conformity apply<br/>independently of withdrawal<br/>(Directive (EU) 2019/771)")
    G2("<b>G2</b> ? The national provision<br/>transposing art. 16(c) and the<br/>seller's own return policy, which<br/>may be more generous")
    T1[\"<b>T1</b> Check the seller's return policy<br/>and, if the watch is faulty, claim<br/>repair or replacement"/]
    R2 --> I1
    F3 --> I1
    I1 ==> K1
    R1 --> I2
    F1 --> I2
    F2 --> I2
    K1 --> I2
    I2 ==> K2
    F4 --> I3
    D1 --> I3
    I3 ==> K3
    R3 --> I4
    K3 --> I4
    I4 ==> X1
    X1 -.->|undercuts| I2
    X1 --> I5
    I5 ==> C1
    C1 -.-|contradicts| K2
    G1 -->|separate remedy| C1
    G2 -->|could widen her options| C1
    T1 -->|next step| C1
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
    class R1,R2,R3 rule
    class D1 definition
    class F1,F2,F3,F4 fact
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3 claim
    class X1 objection
    class C1 conclusion
    class G1,G2 gap
    class T1 action
    linkStyle 14,17 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-legal-reasoning -->

<!-- BEGIN GENERATED: check-legal-reasoning -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: She cannot rely on the statutory right of withdrawal for the engraved watch | 0.90 | IN |
<!-- END GENERATED: check-legal-reasoning -->

## How and why

The analysis starts with the general right, because a lawyer would: art. 9 is taken apart into its conditions (a distance contract, a consumer, the 14-day period), each matched to a fact. The period is a strict computation from delivery (I1), so that step is deductive. Applying art. 9 itself is defeasible (I2), because the directive attaches exceptions to it, and art. 16(c) is one of them.

The decisive question is whether an engraved watch is "clearly personalised". That term is vague, so the graph gives it a definition (D1) and treats engraving at the buyer's request as a near-paradigm case: the classification step has strength 0.9 rather than 1 because some engravings can be removed. The exception then follows by modus ponens and undercuts the general right, which drops to 0.10. Everything turns on one fact, the engraving at her request (F4): if it were doubtful, below 0.5, the conclusion would no longer be accepted. That is also where the user should look first if the seller disputes the claim.

<!-- BEGIN GENERATED: xai-legal-reasoning -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.90, against 0.00 with no premise established; Shapley values):
  - F4 +0.90 — The watch was engraved with her initials at her request

**Why this conclusion and not the alternative (contrast).**
- C1 (0.90) rather than K2 (0.10), which it contradicts.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F4 falls below 0.50 (now 0.95; a change of 0.45).
<!-- END GENERATED: xai-legal-reasoning -->
