# Example: a sales bonus worth up to 60 % of pay

Skill: `bank-personnel-management` · Graph: [graphs/bank-personnel-management.json](graphs/bank-personnel-management.json)

## Question

A hypothetical retail bank proposes paying branch staff a bonus for each card, overdraft and insurance policy they sell, up to 60 % of base pay, against monthly branch targets. The plan has no qualitative criteria such as complaints, cancellations or suitability, no deferral, and no malus or clawback. Is it sound?

## Answer

No. The plan carries a high risk of mis-selling and falls short of the European Banking Authority's guidelines on pay for sales staff; it should be redesigned before launch (support 0.70).

The plan pays for volume and is blind to whether customers needed what they bought. Under the EBA guidelines (EBA/GL/2016/06), pay for sales staff should not create incentives to put the seller's or the bank's interest ahead of the consumer's, and it should take account of qualitative criteria such as fair treatment. A bonus paid on product counts alone, with nothing that can be reduced or reclaimed when sales go wrong, is the design the guidelines are written against.

The design has failed before. In 2016 the US Consumer Financial Protection Bureau fined Wells Fargo $100 million after employees, under sales targets and incentive pay, opened accounts that customers had not authorised; the bank's own analysis counted more than two million that may not have been. The plan here has monthly rather than daily targets, which softens the comparison a little but does not remove the feature that mattered, pay tied to product counts.

Graded against an explicit definition, a bonus that can reach 60 % of base pay means full reliance on sales pay: the scale reaches 1 at 50 %. Management's reply, that staff are honest and customers sign for every product, misses the point. The regulator traced the Wells Fargo case to an incentive programme that was not monitored carefully, which thousands of employees gamed. Incentive pay as such is not the problem, and the CFPB said so at the time; an unmonitored design that pays for volume is.

A sounder plan caps the sales bonus well below base pay, weights it on quality (complaints, cancellations within 90 days, suitability reviews), defers part of it with malus and clawback, and monitors outcomes by branch and seller. The same data, broken down by gender, would also feed the bank's pay-transparency reporting.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-bank-personnel-management -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is a per-product sales bonus of up<br/>to 60% of base pay, with no<br/>clawback, a sound plan for branch<br/>staff?"}
    F1["<b>F1</b> Plan (hypothetical): a bonus for<br/>each card, overdraft and insurance<br/>policy sold, up to 60% of base<br/>pay, against monthly branch …"]
    F2["<b>F2</b> The plan has no qualitative<br/>criteria (complaints,<br/>cancellations, suitability), no<br/>deferral and no malus or clawback"]
    I1(("Mech · s 0.85 · v 0.85"))
    K1("<b>K1</b> The plan rewards volume regardless<br/>of customer need, which opens a<br/>path to mis-selling<br/><i>v 0.85</i>")
    R1[["<b>R1</b> EBA/GL/2016/06: pay for sales<br/>staff must not create incentives<br/>to favour the staff member's or<br/>the bank's interests to the …"]]
    I2(("Sub · v 1.00"))
    K2("<b>K2</b> The plan falls short of the EBA<br/>guidelines on pay for sales staff<br/><i>v 1.00</i>")
    E1[/"<b>E1</b> Wells Fargo (2016): spurred by<br/>sales targets and incentive pay,<br/>employees opened more than two<br/>million accounts that customers …<br/><i>p 0.95</i>"/]
    I3(("Ana · s 0.75 · v 0.70"))
    K3("<b>K3</b> The same incentive design has<br/>produced large-scale mis-selling<br/>before<br/><i>v 0.70</i>")
    X2[/"<b>X2</b> Wells Fargo set daily targets<br/>enforced by managers; this plan's<br/>targets are monthly<br/><i>μ 0.30</i>"\]
    D1[\"<b>D1</b> Heavy reliance on sales pay: μ = 0<br/>when the sales bonus can reach at<br/>most 10% of base pay, rising<br/>linearly to 1 at 50%"\]
    I4(("Calc · v 1.00"))
    K4("<b>K4</b> With a bonus of up to 60% of base<br/>pay, the plan relies fully on<br/>sales pay under D1<br/><i>v 1.00</i>")
    I5(("DMP · s 0.90 · v 0.70"))
    C1(["<b>C1</b> The plan carries a high risk of<br/>mis-selling and falls short of the<br/>EBA guidelines; redesign it before<br/>launch<br/><i>v 0.70</i>"])
    X1[/"<b>X1</b> Our staff are honest, and every<br/>customer signs for each product<br/><i>μ 0.50</i>"\]
    E2[/"<b>E2</b> The regulator traced the Wells<br/>Fargo case to an incentive<br/>programme that was not monitored<br/>carefully, which thousands of …<br/><i>p 0.90</i>"/]
    V1["<b>V1</b> Bonus per product sold"]
    V2["<b>V2</b> Pressure to sell"]
    V3["<b>V3</b> Products sold"]
    V4["<b>V4</b> Unsuitable or unauthorised sales"]
    V5["<b>V5</b> Outcome monitoring and quality<br/>criteria"]
    G1("<b>G1</b> ? Cancellations within 90 days,<br/>complaints and unused products per<br/>seller, and bonus outcomes by<br/>gender")
    T1[\"<b>T1</b> Redesign: cap the sales bonus well<br/>below base pay, weight it on<br/>quality (complaints,<br/>cancellations, suitability …"/]
    F1 --> I1
    F2 --> I1
    I1 ==> K1
    F1 --> I2
    F2 --> I2
    R1 --> I2
    I2 ==> K2
    K1 --> I3
    E1 --> I3
    I3 ==> K3
    X2 -.->|undercuts| I3
    K1 -.->|attacks 0.60| X2
    F1 --> I4
    D1 --> I4
    I4 ==> K4
    K2 --> I5
    K3 --> I5
    K4 --> I5
    I5 ==> C1
    X1 -.->|attacks| C1
    E2 -.->|attacks 0.70| X1
    V1 -->|causes| V2
    V2 -->|causes| V3
    V2 -->|causes| V4
    V5 -->|causes −| V4
    K1 -->|names the gaming path| V4
    G1 -->|would monitor| T1
    T1 -->|remedy| C1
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
    class F1,F2 fact
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3,K4 claim
    class R1 rule
    class E1,E2 evidence
    class X2,X1 objection
    class D1 definition
    class C1 conclusion
    class V1,V2,V3,V4,V5 entity
    class G1 gap
    class T1 action
    linkStyle 10,11,19,20 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-bank-personnel-management -->

<!-- BEGIN GENERATED: check-bank-personnel-management -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: The plan carries a high risk of mis-selling and falls short of the EBA guidelines; redesign it before launch | 0.70 | IN |
<!-- END GENERATED: check-bank-personnel-management -->

## How and why

The graph has two layers. The argument layer reaches the conclusion through three findings: the plan conflicts with the guidelines (subsumption, certain on the plan's own terms), it relies fully on sales pay (computation on a stated membership function), and the same design has failed before (analogy). Beside it, the causal layer draws the mechanism the argument talks about: the bonus raises pressure to sell, pressure raises both sales and unsuitable sales, and monitoring pushes unsuitable sales down. The checker flags unsuitable sales as a collider of pressure and monitoring, a reminder that studying only the branches with mis-selling problems would distort how the two appear to relate.

The analogy is the weakest step (strength 0.75), and the graph shows why it is not weaker. The difference between daily and monthly targets undercuts it (X2), and the shared decisive feature answers that difference in part. The conclusion combines the three findings in one step, so it can be no stronger than the analogy, which is why it stands at 0.70 and not 0.90. A reader who set the precedent aside would still have a plan that breaks the guidelines and relies fully on sales pay, reason enough to redesign it, but would lose the strongest evidence that the risk is practical rather than theoretical.

The honesty objection (X1) is answered by evidence about design, not by a claim about staff. That keeps the argument where the guidelines put it: on incentives and controls, not on individual intent.

<!-- BEGIN GENERATED: xai-bank-personnel-management -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.70, against 0.00 with no premise established; Shapley values):
  - F1 +0.22 — Plan (hypothetical): a bonus for each card, overdraft and insurance policy sold, up to 60% of base pay, against monthly branch targets
  - F2 +0.22 — The plan has no qualitative criteria (complaints, cancellations, suitability), no deferral and no malus or clawback
  - E1 +0.22 — Wells Fargo (2016): spurred by sales targets and incentive pay, employees opened more than two million accounts that customers may not have authorised; the CFPB fined the bank $100 million
  - E2 +0.04 — The regulator traced the Wells Fargo case to an incentive programme that was not monitored carefully, which thousands of employees gamed; the cause was the design, not a few dishonest people
  - X1 -0.01 — Our staff are honest, and every customer signs for each product

**Why this conclusion and not the alternative (contrast).**
- C1 (0.70) rather than objection X1 (0.30) against C1: it is answered by E2.
- C1 (0.70) rather than objection X2 (0.30) against I3: it is answered by K1.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if E1 falls below 0.50 (now 0.95; a change of 0.45).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-bank-personnel-management -->
