# Example: does the viral photo show flooding in City X this week?

Skill: `osint-analysis` · Graph: [graphs/osint-analysis.json](graphs/osint-analysis.json)

## Question

A photo shared widely yesterday claims to show flooding in City X this week. Is the claim true? (Places and accounts are placeholders.)

## Answer

The claim is false. The photo is almost certainly (95–99 %) an older image from Country Y recirculated with a false caption: an identical copy appears in a news article archived in 2019, the street signs are in a language not used in City X, and City X recorded no heavy rain this week. Confidence is moderate to high: the decisive item is the archived copy, and the photographer and exact location in Country Y are still unidentified. The reposts that repeat the City X claim all cite the viral post, so they add no independent support.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-osint-analysis -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Does the photo show flooding in<br/>City X this week?"}
    S1[("<b>S1</b> Viral post by account A, shared<br/>about 40,000 times")]
    S2[("<b>S2</b> News article on floods in Country<br/>Y containing the same photo")]
    E1[/"<b>E1</b> Reverse image search finds the<br/>identical photo in the Country Y<br/>article, archived in 2019<br/><i>p 0.95</i>"/]
    E2[/"<b>E2</b> Street signs in the photo are in a<br/>language not used in City X<br/><i>p 0.80</i>"/]
    E3[/"<b>E3</b> City X's weather service recorded<br/>no heavy rain this week<br/><i>p 0.85</i>"/]
    E4[/"<b>E4</b> Reposts by outlets B and C repeat<br/>the City X claim, all citing the<br/>viral post"/]
    H1{{"<b>H1</b> The photo shows City X this week<br/><i>prior 0.40</i>"}}
    H2{{"<b>H2</b> The photo is older and from<br/>elsewhere, recirculated with a<br/>false caption<br/><i>prior 0.40</i>"}}
    H3{{"<b>H3</b> The photo was recently manipulated<br/>or generated<br/><i>prior 0.20</i>"}}
    R1[["<b>R1</b> ICD 203: a probability of 95–99 %<br/>is expressed as 'almost certain'"]]
    I1(("Bayes · s 0.90 · v 0.90"))
    C1(["<b>C1</b> The claim is false: the photo is<br/>almost certainly an older image<br/>from Country Y, recirculated with<br/>a false caption<br/><i>v 0.90</i>"])
    G1("<b>G1</b> ? The original photographer and<br/>the exact location in Country Y<br/>are not yet identified")
    T1[\"<b>T1</b> Reply with the 2019 article and<br/>its archive link; ask platforms to<br/>add context"/]
    E1 -.->|derived from| S2
    E4 -.->|derived from| S1
    E1 -.->|against| H1
    E1 -->|for| H2
    E1 -.->|against| H3
    E2 -.->|against| H1
    E2 -->|for| H2
    E2 -->|for| H3
    E3 -.->|against| H1
    E3 -->|for| H2
    E3 -->|for| H3
    E4 -->|for| H1
    E4 -->|for| H2
    E4 -->|for| H3
    H2 --> I1
    I1 ==> C1
    G1 -->|still open| C1
    T1 -->|next step| C1
    R1 -->|verbal scale| C1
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
    class S1,S2 source
    class E1,E2,E3,E4 evidence
    class H1,H2,H3 hypothesis
    class R1 rule
    class I1 inference
    class C1 conclusion
    class G1 gap
    class T1 action
    linkStyle 2,4,5,8 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-osint-analysis -->

<!-- BEGIN GENERATED: check-osint-analysis -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: The claim is false: the photo is almost certainly an older image from Country Y, recirculated with a false caption | 0.90 | IN |

| hypothesis | prior | posterior |
|---|---|---|
| H1: The photo shows City X this week | 0.40 | 0.001 |
| H2: The photo is older and from elsewhere, recirculated with a false caption | 0.40 | 0.974 |
| H3: The photo was recently manipulated or generated | 0.20 | 0.025 |
<!-- END GENERATED: check-osint-analysis -->

## How and why

The question is set up as Analysis of Competing Hypotheses: the photo is what it claims, it is an older image from elsewhere, or it was manipulated or generated recently. Each item of evidence gets a likelihood under every hypothesis, so its diagnostic value is explicit. The archived 2019 copy is forty-five times more probable if the photo is recycled than if it was taken this week; the signage and the weather record point the same way; the reposts are equally likely under every hypothesis and so carry no weight at all, which the graph shows by their likelihoods and by their provenance edge to the viral post.

The verbal judgment follows the ICD 203 scale: a posterior of 0.97 is "almost certain". Confidence is reported separately, because it is about the basis of the judgment rather than the event. No single item, changed on its own, would overturn the conclusion, since three independent lines of evidence point to the same hypothesis; the archived copy contributes most because it alone nearly settles the matter.

<!-- BEGIN GENERATED: xai-osint-analysis -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.90, against 0.40 with no premise established; Shapley values):
  - E1 +0.33 — Reverse image search finds the identical photo in the Country Y article, archived in 2019
  - E2 +0.09 — Street signs in the photo are in a language not used in City X
  - E3 +0.08 — City X's weather service recorded no heavy rain this week

**Why this conclusion and not the alternative (contrast).**
- H2 (posterior 0.974) rather than H1 (posterior 0.001): priors 0.400 vs 0.400; E1 favours H2 by a factor of 45; E2 favours H2 by a factor of 8; E3 favours H2 by a factor of 9; E4 favours H2 by a factor of 1.
- H2 (posterior 0.974) rather than H3 (posterior 0.025): priors 0.400 vs 0.200; E1 favours H2 by a factor of 18; E2 favours H2 by a factor of 1.33; E3 favours H2 by a factor of 1; E4 favours H2 by a factor of 1.

**Smallest change that would flip it (counterfactual).**
- No single premise, changed on its own, would overturn C1: it rests on independent lines of support or on background rules only.
<!-- END GENERATED: xai-osint-analysis -->
