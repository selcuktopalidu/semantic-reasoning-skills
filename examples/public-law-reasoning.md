# Example: a blanket ban on demonstrations near hospitals

Skill: `public-law-reasoning` · Graph: [graphs/public-law-reasoning.json](graphs/public-law-reasoning.json)

## Question

A hypothetical Act bans every meeting and demonstration march within 1 km of any hospital, at all hours and with no exceptions. In the city studied, the zones around its 14 hospitals cover 9 of its 10 central squares. Is the ban compatible with the right of assembly under Arts. 34 and 13 of the Turkish Constitution and Art. 11 of the European Convention on Human Rights?

## The proportionality test

| stage | what is asked | result |
|---|---|---|
| legal basis and aim | Is the restriction laid down by law, for a purpose the Constitution lists? | passed: an Act, protecting patients' health and the rights of others |
| suitability | Does it serve that purpose at all? | passed (support 0.90) |
| necessity | Would a less restrictive means serve the purpose almost as well? | failed: noise limits, clear ambulance routes and conditions on individual events (support 0.85) |
| balancing | Does the gain for the purpose outweigh the loss to the right? | failed: W = 8 on Alexy's weight formula, under stated weights (support 0.90) |

## Answer

Probably not (support 0.75). The ban clears the first two stages: it is enacted by Parliament, it pursues aims the Constitution names, and keeping crowds away from wards does protect patients.

It fails necessity. Noise limits near wards, clear ambulance routes, and time and place conditions on individual events, given with reasons and open to judicial review, would protect patients almost as well while leaving most of the city's public space open. In *Lashmankin and Others v. Russia* (2017) the European Court found blanket bans on public events at certain locations not necessary in a democratic society.

It also fails balancing. Rate the interference with assembly as serious, since the ban closes nine of ten central squares at all hours. Rate the extra protection a blanket ban adds over targeted conditions as light, and only plausibly real. Alexy's weight formula then gives 8 in favour of the right. Those ratings are judgements and are shown as an assumption in the graph; a court that rated the gain for patients higher would need to say why targeted conditions fall short.

The objection that patients' health outweighs assembly loses most of its force once targeted measures are on the table. What survives of it is the 0.25 the conclusion leaves open. The legislative record would show whether Parliament considered targeted alternatives and why it rejected them; that would sharpen the necessity finding in either direction.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-public-law-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is a blanket ban on demonstrations<br/>within 1 km of hospitals<br/>compatible with the right of<br/>assembly?"}
    F1["<b>F1</b> The Act bans every meeting and<br/>demonstration march within 1 km of<br/>any hospital, at all hours, with<br/>no exceptions"]
    F2[/"<b>F2</b> In the city studied, the 1 km<br/>zones around its 14 hospitals<br/>cover 9 of its 10 central squares<br/>(municipal map)<br/><i>p 0.90</i>"/]
    R1[["<b>R1</b> Constitution Art. 34: everyone may<br/>hold unarmed and peaceful meetings<br/>and marches without prior<br/>permission; restrictions only by …"]]
    R2[["<b>R2</b> Constitution Art. 13 and ECHR Art.<br/>11(2): restrictions must have a<br/>legal basis and a legitimate aim,<br/>leave the essence intact and be …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> The ban has a legal basis and<br/>pursues listed aims (patients'<br/>health, the rights of others)<br/><i>v 1.00</i>")
    I2(("DMP · s 0.90 · v 0.90"))
    K2("<b>K2</b> The ban is suitable to serve those<br/>aims<br/><i>v 0.90</i>")
    R3[["<b>R3</b> Necessity: a restriction fails if<br/>a less restrictive means would<br/>serve the aim almost as well;<br/>blanket location bans need …"]]
    E1[/"<b>E1</b> Targeted means are available:<br/>noise limits near wards, clear<br/>ambulance routes, and time and<br/>place conditions on individual …<br/><i>p 0.90</i>"/]
    I3(("DMP · s 0.85 · v 0.85"))
    K3("<b>K3</b> The blanket ban is not necessary:<br/>targeted conditions would protect<br/>patients almost as well<br/><i>v 0.85</i>")
    A1>"<b>A1</b> Weights on Alexy's scale:<br/>interference with assembly serious<br/>(4), since the ban covers most<br/>central squares at all hours …"]
    I4(("Calc · v 0.90"))
    K4("<b>K4</b> Balancing favours the right of<br/>assembly (W = 8)<br/><i>v 0.90</i>")
    I5(("MP · v 0.85"))
    I6(("MP · v 0.90"))
    C1(["<b>C1</b> The blanket ban is likely<br/>incompatible with Arts. 34 and 13<br/>of the Constitution and Art. 11<br/>ECHR: it has a legal basis and a …<br/><i>v 0.75</i>"])
    X1[/"<b>X1</b> Patients' lives and health<br/>outweigh assembly; only an<br/>absolute ban guarantees quiet<br/>around hospitals<br/><i>μ 0.40</i>"\]
    G1("<b>G1</b> ? The legislative record: whether<br/>Parliament considered targeted<br/>alternatives and why it rejected<br/>them")
    T1[\"<b>T1</b> Replace the blanket ban with<br/>targeted conditions: noise limits<br/>near wards, clear ambulance<br/>routes, case-by-case conditions …"/]
    F1 --> I1
    R1 --> I1
    I1 ==> K1
    F1 --> I2
    I2 ==> K2
    F1 --> I3
    E1 --> I3
    R3 --> I3
    I3 ==> K3
    F1 --> I4
    F2 --> I4
    A1 --> I4
    I4 ==> K4
    K3 --> I5
    R2 --> I5
    I5 ==> C1
    K4 --> I6
    R2 --> I6
    I6 ==> C1
    K1 -->|stage passed| C1
    K2 -->|stage passed| C1
    X1 -.->|attacks| C1
    E1 -.->|attacks 0.75| X1
    G1 -->|would test| I3
    T1 -->|remedies| C1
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
    class F1 fact
    class F2,E1 evidence
    class R1,R2,R3 rule
    class I1,I2,I3,I4,I5,I6 inference
    class K1,K2,K3,K4 claim
    class A1 assumption
    class C1 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 21,22 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-public-law-reasoning -->

<!-- BEGIN GENERATED: check-public-law-reasoning -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: The blanket ban is likely incompatible with Arts. 34 and 13 of the Constitution and Art. 11 ECHR: it has a legal basis and a legitimate aim but fails necessity and balancing | 0.75 | IN |
<!-- END GENERATED: check-public-law-reasoning -->

## How and why

The test is a chain, so the graph keeps the stages apart. Legal basis and aim are subsumption, and certain on these facts. Suitability is a default, because a measure can be poorly fitted to its aim, but here the fit is plain (0.90). The two failures are what carry the conclusion, and each is a separate route to it: failing necessity is enough, and so is failing balancing. That is why the conclusion is supported by two modus ponens steps, not one.

Balancing is arithmetic on judgements. The formula itself is not in dispute; the weights are. Putting them in a visible assumption (A1) moves the disagreement to where a reader can see it and argue with it. The step from the weights to W = 8 is then deduction.

The objection X1 is attacked by the evidence of alternatives, not by a counter-principle. Lives and health do matter more than a march in the abstract; the question is whether a blanket ban buys anything for them that targeted rules do not. E1 answers that it buys little, and the weight of 0.75 records that it does not answer it completely.

<!-- BEGIN GENERATED: xai-public-law-reasoning -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.75, against 0.00 with no premise established; Shapley values):
  - F1 +0.45 — The Act bans every meeting and demonstration march within 1 km of any hospital, at all hours, with no exceptions
  - E1 +0.23 — Targeted means are available: noise limits near wards, clear ambulance routes, and time and place conditions on individual events with reasons and judicial review
  - F2 +0.06 — In the city studied, the 1 km zones around its 14 hospitals cover 9 of its 10 central squares (municipal map)
  - A1 +0.06 — Weights on Alexy's scale: interference with assembly serious (4), since the ban covers most central squares at all hours; extra protection for patients beyond targeted conditions light (1), plausible (reliability 1/2)
  - X1 -0.06 — Patients' lives and health outweigh assembly; only an absolute ban guarantees quiet around hospitals

**Why this conclusion and not the alternative (contrast).**
- C1 (0.75) rather than objection X1 (0.25) against C1: it is answered by E1.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-public-law-reasoning -->
