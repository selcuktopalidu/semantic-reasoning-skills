# Example: turning a SWOT into a decision

Skill: `swot-analysis` · Graph: [graphs/swot-analysis.json](graphs/swot-analysis.json)

## Question

A hypothetical regional university is considering an online MSc in data science. The board wants a self-funding programme that serves regional employers, with at least 40 students a year by year three. The draft SWOT lists six faculty members with applied experience and three partner firms as strengths; no instructional designers and full teaching loads as weaknesses; employer demand as an opportunity; cheaper large online providers as a threat; and national funding for digital-skills programmes as a strength. Should the university launch, and how?

## The TOWS matrix

Strategies come from pairing items across the quadrants. Each was scored on fit with the board's objective (weight 0.35), feasibility (0.25), evidence (0.25) and cost (0.15).

| | **Strengths**: six applied faculty; three partner firms | **Weaknesses**: no instructional design or online experience; full loads |
|---|---|---|
| **Opportunities**: regional employer demand; national digital-skills funding | SO: a project-based programme built with the partner firms (0.745) | WO: use the funding for a shared instructional-design team with a platform partner (0.745) |
| **Threats**: cheaper large online providers | ST: recruit nationally below the large providers' price (0.290) | WT: not developed here |

## Answer

Launch, in two steps: first build online capacity with the national funding (WO), then the project-based programme with the partner firms (SO). Do not try to compete on price (support 0.80).

One item in the draft is in the wrong quadrant. National funding is decided outside the university, so it is an opportunity, not a strength. The correction matters: once it sits among the opportunities, it pairs with the weaknesses and becomes the way to pay for instructional design.

The SO and WO strategies tie at 0.745. The tie is broken by dependence rather than by score: the project-based programme cannot run online without instructional designers, and the six faculty members have no spare time to fill the gap themselves. WO supplies both, so it goes first. Price competition scores 0.29: the university has nothing that would let it undercut large providers for long.

The worry that an online programme needs national scale to break even is fair in general but weak here. The partner firms have signed letters of intent for 15 sponsored places a year, more than a third of the target, before any marketing. Two figures are missing: how sensitive regional students are to price, and what an online module really costs to produce. A one-module pilot with the partner firms would supply both before the full commitment.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-swot-analysis -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Should the university launch an<br/>online MSc in data science, and<br/>with which strategy?"}
    D1[\"<b>D1</b> Objective (hypothetical): a<br/>self-funding online MSc that<br/>serves regional employers, with at<br/>least 40 students a year by year …"\]
    F1["<b>F1</b> Six faculty members have applied<br/>data-science experience"]
    F2["<b>F2</b> Three regional firms already<br/>co-supervise student projects"]
    F3["<b>F3</b> No instructional designers and no<br/>experience of running an online<br/>programme"]
    F4["<b>F4</b> Teaching loads of the six are<br/>already at their limit"]
    F5[/"<b>F5</b> A survey of 40 regional employers<br/>reports unmet demand for data<br/>analysts<br/><i>p 0.80</i>"/]
    F6["<b>F6</b> Large online providers offer<br/>similar degrees at lower prices"]
    F7["<b>F7</b> The draft SWOT lists national<br/>funding for digital-skills<br/>programmes as a strength"]
    R1[["<b>R1</b> Strengths and weaknesses are<br/>internal and within the<br/>organisation's control;<br/>opportunities and threats are …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> National funding for digital<br/>skills is an opportunity, not a<br/>strength<br/><i>v 1.00</i>")
    I2(("DMP · s 0.85 · v 0.80"))
    K2("<b>K2</b> SO: a project-based programme<br/>built with the partner firms for<br/>regional employers<br/><i>v 0.80</i>")
    I3(("DMP · s 0.85 · v 0.85"))
    K3("<b>K3</b> WO: use the national funding to<br/>build a shared<br/>instructional-design team with a<br/>platform partner<br/><i>v 0.85</i>")
    I4(("DMP · s 0.85 · v 0.85"))
    K4("<b>K4</b> ST: recruit nationally at a price<br/>below the large providers, relying<br/>on the faculty's reputation<br/><i>v 0.85</i>")
    I5(("MCDM · s 0.85 · v 0.80"))
    K5("<b>K5</b> SO and WO tie at 0.745; ST scores<br/>0.29<br/><i>v 0.80</i>")
    I6(("DMP · s 0.85 · v 0.80"))
    C1(["<b>C1</b> Launch: build online capacity with<br/>the national funding first (WO),<br/>then the project-based programme<br/>with partner firms (SO); do not …<br/><i>v 0.80</i>"])
    X1[/"<b>X1</b> An online programme needs national<br/>scale to break even<br/><i>μ 0.40</i>"\]
    E1[/"<b>E1</b> The partner firms have signed<br/>letters of intent for 15 sponsored<br/>places a year<br/><i>p 0.80</i>"/]
    G1("<b>G1</b> ? Price sensitivity of regional<br/>students and the real cost of<br/>producing an online module")
    T1[\"<b>T1</b> Run a one-module pilot with the<br/>partner firms before committing to<br/>the full programme"/]
    F7 --> I1
    R1 --> I1
    I1 ==> K1
    F1 --> I2
    F2 --> I2
    F5 --> I2
    I2 ==> K2
    F3 --> I3
    F4 --> I3
    K1 --> I3
    I3 ==> K3
    F1 --> I4
    F6 --> I4
    I4 ==> K4
    K2 --> I5
    K3 --> I5
    K4 --> I5
    D1 --> I5
    I5 ==> K5
    K5 --> I6
    F3 --> I6
    F4 --> I6
    I6 ==> C1
    X1 -.->|attacks| C1
    E1 -.->|attacks 0.80| X1
    G1 -->|would settle| X1
    T1 -->|tests| C1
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
    class F1,F2,F3,F4,F6,F7 fact
    class F5,E1 evidence
    class R1 rule
    class I1,I2,I3,I4,I5,I6 inference
    class K1,K2,K3,K4,K5 claim
    class C1 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 23,24 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-swot-analysis -->

<!-- BEGIN GENERATED: check-swot-analysis -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Launch: build online capacity with the national funding first (WO), then the project-based programme with partner firms (SO); do not compete on price | 0.80 | IN |
<!-- END GENERATED: check-swot-analysis -->

## How and why

A SWOT list is not an argument, so the graph starts from the board's objective and treats each item as a premise. The classification test is a rule, and the misplaced item is corrected by subsumption under it before anything is paired. Each strategy is then a claim supported by a step whose premises are exactly the items it pairs, which makes it easy to see, for example, that the ST strategy uses only one strength.

The scoring step is an explicit multi-criteria decision with stated weights. Its scores are judgements, so the step has strength 0.85, and the graph does not pretend that a weighted sum settles the matter: the tie between SO and WO is broken by a separate step that cites the two weaknesses SO cannot get around.

The conclusion's support of 0.80 traces back to the employer survey (p 0.8), the one item that is evidence rather than a fact about the university itself. A better survey, or the pilot's enrolment figures, would raise it.

<!-- BEGIN GENERATED: xai-swot-analysis -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.80, against 0.00 with no premise established; Shapley values):
  - F1 +0.11 — Six faculty members have applied data-science experience
  - F2 +0.11 — Three regional firms already co-supervise student projects
  - F3 +0.11 — No instructional designers and no experience of running an online programme
  - F4 +0.11 — Teaching loads of the six are already at their limit
  - F5 +0.11 — A survey of 40 regional employers reports unmet demand for data analysts
  - F6 +0.11 — Large online providers offer similar degrees at lower prices
  - F7 +0.11 — The draft SWOT lists national funding for digital-skills programmes as a strength
  - E1 +0.02 — The partner firms have signed letters of intent for 15 sponsored places a year

**Why this conclusion and not the alternative (contrast).**
- C1 (0.80) rather than objection X1 (0.20) against C1: it is answered by E1.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F5 falls below 0.50 (now 0.80; a change of 0.30).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F3 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-swot-analysis -->
