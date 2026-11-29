# Example: should the city ban ice cream to cut drownings?

Skill: `semantic-reasoning-graph` · Graph: [graphs/semantic-reasoning-graph.json](graphs/semantic-reasoning-graph.json)

## Question

Ice cream sales and drownings rise and fall together over the year. Should the city ban ice cream to reduce drownings?

## Answer

No. The correlation is real but it is produced by a common cause, hot weather, which drives both ice cream consumption and swimming. A ban is an intervention on ice cream, and in that causal structure no path runs from ice cream to drowning, so the ban would leave the risk where it is. Measures that act on swimming exposure (lifeguards, safety campaigns, warnings on hot days) would. Supported to degree 0.85.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-semantic-reasoning-graph -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Should the city ban ice cream to<br/>reduce drownings?"}
    E1[/"<b>E1</b> Monthly ice cream sales and<br/>drownings are strongly correlated<br/><i>p 0.95</i>"/]
    F1["<b>F1</b> Both series peak in the hottest<br/>months<br/><i>p 0.95</i>"]
    R1[["<b>R1</b> Hot weather raises both ice cream<br/>consumption and time spent<br/>swimming; more swimming means more<br/>drownings<br/><i>p 0.90</i>"]]
    I0(("Gen · s 0.40 · v 0.10"))
    K0("<b>K0</b> Eating ice cream causes drownings<br/><i>v 0.10</i>")
    X1[/"<b>X1</b> A correlation alone does not show<br/>causation when a common cause is<br/>available (cum hoc ergo propter<br/>hoc)<br/><i>μ 0.90</i>"\]
    I1(("IBE · s 0.85 · v 0.85"))
    K1("<b>K1</b> The correlation is produced by a<br/>common cause, hot weather<br/><i>v 0.85</i>")
    R2[["<b>R2</b> An intervention on X changes Y<br/>only through directed causal paths<br/>from X to Y"]]
    I2(("do() · s 0.90 · v 0.85"))
    C1(["<b>C1</b> No: a ban on ice cream would not<br/>reduce drownings<br/><i>v 0.85</i>"])
    T1[\"<b>T1</b> Act on the causal path instead:<br/>lifeguards, water-safety campaigns<br/>and warnings on hot days"/]
    V1["<b>V1</b> Hot weather"]
    V2["<b>V2</b> Ice cream consumption"]
    V3["<b>V3</b> Swimming exposure"]
    V4["<b>V4</b> Drownings"]
    E1 --> I0
    I0 ==> K0
    X1 -.->|undercuts| I0
    E1 --> I1
    F1 --> I1
    R1 --> I1
    I1 ==> K1
    K1 -.->|attacks| K0
    K1 --> I2
    R2 --> I2
    I2 ==> C1
    K0 -.->|attacks| C1
    T1 -->|instead| C1
    C1 -.->|answers| Q1
    V1 -->|causes| V2
    V1 -->|causes| V3
    V3 -->|causes| V4
    V2 -.-|correlates| V4
    K1 -->|names the common cause| V1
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
    class E1 evidence
    class F1 fact
    class R1,R2 rule
    class I0,I1,I2 inference
    class K0,K1 claim
    class X1 objection
    class C1 conclusion
    class T1 action
    class V1,V2,V3,V4 entity
    linkStyle 2,7,11 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-semantic-reasoning-graph -->

<!-- BEGIN GENERATED: check-semantic-reasoning-graph -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: No: a ban on ice cream would not reduce drownings | 0.85 | IN |
<!-- END GENERATED: check-semantic-reasoning-graph -->

## How and why

The argument for the ban is a single inductive step from co-movement to causation (I0). It is weak to begin with (strength 0.4), and the objection X1 undercuts it: correlation alone does not establish causation when a common cause is available. The rival explanation (I1) is an abduction, chosen because it accounts for both the correlation and its timing and rests on a known mechanism (R1), while nothing links ice cream itself to drowning. Once the common cause is accepted, the policy question becomes a question about an intervention, which is why the final step (I2) uses the causal rule R2 rather than the correlation: intervening on a variable changes an outcome only along directed paths from it.

The causal sub-graph V1–V4 records the structure the abduction assumes; the checker flags V1 as a common cause of the correlated pair, which is exactly the point of the analysis and is acknowledged in the graph. Weakening the mechanism R1 below 0.5 would be the smallest change that brings the conclusion down, so the answer depends most on that piece of background knowledge, and data on swimming numbers by month would be the natural way to check it.

<!-- BEGIN GENERATED: xai-semantic-reasoning-graph -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.85, against 0.00 with no premise established; Shapley values):
  - E1 +0.28 — Monthly ice cream sales and drownings are strongly correlated
  - F1 +0.28 — Both series peak in the hottest months
  - R1 +0.28 — Hot weather raises both ice cream consumption and time spent swimming; more swimming means more drownings

**Why this conclusion and not the alternative (contrast).**
- C1 (0.85) rather than objection K0 (0.10) against C1: it is answered by K1.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if R1 falls below 0.50 (now 0.90; a change of 0.40).
- C1 would no longer be accepted if E1 falls below 0.50 (now 0.95; a change of 0.45).
- C1 would no longer be accepted if F1 falls below 0.50 (now 0.95; a change of 0.45).
<!-- END GENERATED: xai-semantic-reasoning-graph -->
