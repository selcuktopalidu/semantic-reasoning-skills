# Example: three personas, checked against the data

Skill: `persona-analysis` · Graph: [graphs/persona-analysis.json](graphs/persona-analysis.json)

## Question

A city's services app (hypothetical) has three draft personas: P1 "busy commuter", P2 "assisted user" and P3 "young early adopter". The team has six months of analytics for 12,000 active users, clustered with fuzzy c-means on nine usage features; 20 user interviews; and call-centre logs. Which personas rest on evidence, and what should change?

## Evidence behind each persona

| persona | analytics | interviews | other sources | verdict |
|---|---|---|---|---|
| P1 busy commuter | cluster 1: 3,720 users with membership ≥ 0.7 (31 %) | 8 of 20 | — | supported, but two groups inside: split |
| P2 assisted user | — | 5, all aged over 65 | 30 % of call-centre calls | supported (0.60) |
| P3 young early adopter | no matching cluster | none | a team workshop | an assumption, not a persona |
| no persona | 2,640 users (22 %) below 0.4 in every cluster | — | — | not covered |

## Answer

Keep P2, split P1 into two personas, stop designing for P3, and find out who the 22 % are (support 0.60).

P1 is the best-supported persona: a cluster of 3,720 strong members and eight interviews that describe the same short, on-the-move sessions. But the cluster holds two groups that differ on age and on use of the parking feature. Drivers who mostly pay for parking and non-drivers who mostly pay bills need different things on the home screen, so one persona would blur a real design choice.

P2 has no analytics cluster, which is expected: people who cannot finish a form online barely show up in usage data. Five interviews describe the need, and the call-centre logs show its scale: three calls in ten come from residents stuck on an online form. Five interviews would be thin on their own; with the logs they are enough to keep P2, though not with high confidence.

P3 came from a team workshop. Nothing in the analytics or the interviews matches it. It may describe someone real, but until data shows that, it is an assumption to test and should not drive design.

Finally, more than a fifth of active users fit no persona well, and residents who never use the app appear in neither data source. About twelve interviews with users from the unmatched group, and non-users recruited through the call centre, would show whom the set is missing.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-persona-analysis -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Which draft personas rest on<br/>evidence, and what should change?"}
    F1["<b>F1</b> App analytics (hypothetical,<br/>June–November 2026): 12,000 active<br/>users; fuzzy c-means with three<br/>clusters on nine usage features"]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> P1 'busy commuter' matches cluster<br/>1, with 3,720 strong members (31%)<br/><i>v 1.00</i>")
    E1[/"<b>E1</b> 8 of 20 interviewees pay bills or<br/>book services in one short session<br/>on the move<br/><i>p 0.90</i>"/]
    E2[/"<b>E2</b> Within cluster 1, two groups<br/>separate on use of the parking<br/>feature and on age<br/><i>p 0.85</i>"/]
    R1[["<b>R1</b> Split a persona whose members form<br/>distinct groups on attributes that<br/>change design decisions"]]
    I2(("Sub · v 0.85"))
    K2("<b>K2</b> P1 should be split into drivers<br/>who mostly pay for parking and<br/>non-drivers who mostly pay bills<br/><i>v 0.85</i>")
    E3[/"<b>E3</b> Five interviewees aged over 65<br/>could not finish an online form<br/>without help<br/><i>p 0.90</i>"/]
    E4[/"<b>E4</b> Call-centre logs: 30% of calls<br/>come from residents who could not<br/>finish an online form<br/><i>p 0.90</i>"/]
    I3(("DMP · s 0.80 · v 0.60"))
    K3("<b>K3</b> P2 'assisted user' is supported<br/><i>v 0.60</i>")
    X1[/"<b>X1</b> Five interviews are too few to<br/>found a persona on<br/><i>μ 0.50</i>"\]
    F2["<b>F2</b> P3 'young early adopter' came from<br/>a team workshop; no cluster or<br/>interview matches it"]
    R2[["<b>R2</b> A persona without supporting data<br/>is an assumption to test, not a<br/>design target"]]
    I4(("Sub · v 1.00"))
    K4("<b>K4</b> P3 is unsupported: treat it as an<br/>assumption to test<br/><i>v 1.00</i>")
    I5(("Calc · v 1.00"))
    K5("<b>K5</b> 22% of users (2,640) fit no<br/>persona well<br/><i>v 1.00</i>")
    I6(("DMP · s 0.85 · v 0.60"))
    C1(["<b>C1</b> Keep P2; split P1 into two<br/>personas; drop P3 as a design<br/>target; study the 22% whom no<br/>persona describes<br/><i>v 0.60</i>"])
    G1("<b>G1</b> ? Residents who never use the app<br/>appear in neither the analytics<br/>nor the interviews")
    T1[\"<b>T1</b> Interview about twelve users from<br/>the unmatched 22% and recruit<br/>non-users through the call centre"/]
    F1 --> I1
    I1 ==> K1
    E1 -->|supports| K1
    K1 --> I2
    E2 --> I2
    R1 --> I2
    I2 ==> K2
    E3 --> I3
    E4 --> I3
    I3 ==> K3
    X1 -.->|undercuts| I3
    E4 -.->|attacks 0.60| X1
    F2 --> I4
    R2 --> I4
    I4 ==> K4
    F1 --> I5
    I5 ==> K5
    K2 --> I6
    K3 --> I6
    K4 --> I6
    K5 --> I6
    I6 ==> C1
    G1 -->|widens| T1
    T1 -->|studies| K5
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
    class I1,I2,I3,I4,I5,I6 inference
    class K1,K2,K3,K4,K5 claim
    class E1,E2,E3,E4 evidence
    class R1,R2 rule
    class X1 objection
    class C1 conclusion
    class G1 gap
    class T1 action
    linkStyle 10,11 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-persona-analysis -->

<!-- BEGIN GENERATED: check-persona-analysis -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Keep P2; split P1 into two personas; drop P3 as a design target; study the 22% whom no persona describes | 0.60 | IN |
<!-- END GENERATED: check-persona-analysis -->

## How and why

Cluster sizes and coverage are computations on memberships, so they carry support 1.00; the judgement is in what to do with them. The rule for splitting a persona is drawn explicitly: split when members form distinct groups on attributes that change design decisions. That puts the burden where it should be, on showing that the difference matters for design, not merely that the data contain it.

The weakest link is P2, and the graph says why. The small number of interviews undercuts the step that supports P2 (X1, an undercutter, because it questions the inference, not the facts). The call-centre logs answer it only in part (weight 0.6), and P2 ends at 0.60. Because the conclusion keeps P2, it can be no better supported than that.

P3 is handled by the same kind of rule as P1, applied to the opposite evidence. A persona without data is not wrong; it is untested, and the graph records it as such instead of quietly dropping it.

<!-- BEGIN GENERATED: xai-persona-analysis -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.60, against 0.00 with no premise established; Shapley values):
  - F1 +0.13 — App analytics (hypothetical, June–November 2026): 12,000 active users; fuzzy c-means with three clusters on nine usage features
  - E2 +0.13 — Within cluster 1, two groups separate on use of the parking feature and on age
  - E3 +0.13 — Five interviewees aged over 65 could not finish an online form without help
  - E4 +0.13 — Call-centre logs: 30% of calls come from residents who could not finish an online form
  - F2 +0.13 — P3 'young early adopter' came from a team workshop; no cluster or interview matches it
  - X1 -0.03 — Five interviews are too few to found a persona on

**Why this conclusion and not the alternative (contrast).**
- C1 (0.60) rather than objection X1 (0.40) against I3: it is answered by E4.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if E2 falls below 0.50 (now 0.85; a change of 0.35).
- C1 would no longer be accepted if E3 falls below 0.50 (now 0.90; a change of 0.40).
- C1 would no longer be accepted if E4 falls below 0.50 (now 0.90; a change of 0.40).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-persona-analysis -->
