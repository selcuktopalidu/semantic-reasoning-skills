# Example: a cash bonus for each Q1 article

Skill: `university-management` · Graph: [graphs/university-management.json](graphs/university-management.json)

## Question

A faculty wants to raise the quality of its research. The dean's office proposes a cash bonus for each article published in a first-quartile (Q1) journal, paid per article and per author. Should the faculty adopt it?

## Answer

No (support 0.80). Fund research time, support staff and equipment instead, and assess research by expert review supported by field-normalised indicators.

The faculty's own aim is quality, which it defines as field-normalised impact and expert judgement of what a piece of work contributes. The bonus pays for something else: the quartile of the journal an article appears in. DORA and the Leiden Manifesto both warn against using journal-based metrics as a stand-in for the quality of articles or researchers, and this scheme would do exactly that, with money attached. That mismatch between aim and instrument is enough to reject it.

The scheme would very likely work on its own terms. When Australia tied funding to publication counts, its share of indexed publications rose by about a quarter (Butler 2003). Rising counts are not the aim, though, and paying per article invites the familiar responses: results split into more papers, submissions steered towards journals that sit just inside the first quartile, longer author lists. Whether quality suffered in Australia is disputed. Butler reported a fall in relative citation impact, and a later re-analysis questions that fall (van den Besselaar, Heyman & Sandström 2017). The graph leaves that dispute open, and the recommendation does not need it settled.

The faculty's own five-year record of Q1 output and field-normalised impact, by department, is the first thing to gather. If the faculty still wants an incentive, it should pilot one that rewards quality in volunteer departments, keep comparable departments as a control, and judge it by difference-in-differences.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-university-management -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Should the faculty pay a cash<br/>bonus per Q1 article to raise<br/>research quality?"}
    F1["<b>F1</b> Proposal (hypothetical): a cash<br/>bonus for each article in a<br/>first-quartile journal, paid per<br/>article and per author"]
    D1[\"<b>D1</b> Research quality, the faculty's<br/>stated aim, means field-normalised<br/>impact and expert judgement of<br/>contributions, not counts of …"\]
    R1[["<b>R1</b> DORA and the Leiden Manifesto: do<br/>not use journal-based metrics as a<br/>surrogate for the quality of<br/>articles or researchers …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> The bonus rewards a surrogate of<br/>quality, not quality<br/><i>v 1.00</i>")
    R2[["<b>R2</b> When an indicator becomes a target<br/>it invites gaming and loses<br/>information (Goodhart, Campbell)"]]
    E1[/"<b>E1</b> After Australia tied funding to<br/>publication counts, its share of<br/>indexed publications rose by about<br/>a quarter (Butler 2003)<br/><i>p 0.90</i>"/]
    E2[/"<b>E2</b> Australia's relative citation<br/>impact fell over the same period<br/>(Butler 2003)<br/><i>p 0.80</i>"/]
    E3[/"<b>E3</b> A re-analysis disputes that impact<br/>fell (van den Besselaar, Heyman &<br/>Sandström 2017)<br/><i>p 0.80</i>"/]
    I2(("Mech · s 0.80 · v 0.80"))
    K2("<b>K2</b> The bonus would likely raise the<br/>number of Q1 articles<br/><i>v 0.80</i>")
    I3(("DMP · s 0.70 · v 0.50"))
    K3("<b>K3</b> Its effect on quality is uncertain<br/>and it invites gaming<br/><i>v 0.50</i>")
    I4(("DMP · s 0.90 · v 0.90"))
    I5(("DMP · s 0.90 · v 0.50"))
    C1(["<b>C1</b> Do not adopt the per-article<br/>bonus; fund research time, support<br/>staff and equipment, and assess<br/>research by expert review …<br/><i>v 0.80</i>"])
    X1[/"<b>X1</b> Incentives work: publication<br/>counts rise quickly under such<br/>schemes<br/><i>v 0.20</i>"\]
    G1("<b>G1</b> ? The faculty's own baseline: Q1<br/>output and field-normalised impact<br/>by department over five years")
    T1[\"<b>T1</b> If an incentive is wanted, pilot a<br/>quality-based scheme in volunteer<br/>departments with a comparison<br/>group and evaluate it by …"/]
    F1 --> I1
    D1 --> I1
    R1 --> I1
    I1 ==> K1
    F1 --> I2
    E1 --> I2
    I2 ==> K2
    F1 --> I3
    R2 --> I3
    E2 --> I3
    I3 ==> K3
    E3 -.->|attacks 0.50| E2
    K1 --> I4
    I4 ==> C1
    K3 --> I5
    I5 ==> C1
    K2 -->|supports| X1
    X1 -.->|attacks| C1
    D1 -.->|attacks 0.80| X1
    G1 -->|would sharpen| C1
    T1 -->|alternative| C1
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
    class D1 definition
    class R1,R2 rule
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3 claim
    class E1,E2,E3 evidence
    class C1 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 11,17,18 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-university-management -->

<!-- BEGIN GENERATED: check-university-management -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Do not adopt the per-article bonus; fund research time, support staff and equipment, and assess research by expert review supported by field-normalised indicators | 0.80 | IN |
<!-- END GENERATED: check-university-management -->

## How and why

Two arguments reach the conclusion. The first is a subsumption: the instrument rewards a surrogate that the faculty's definition and two international statements reject. The second runs through the expected effects: the bonus will raise counts, and its effect on quality is uncertain and open to gaming.

The second argument is where the evidence is contested, and the graph shows the contest rather than resolving it. The re-analysis (E3) attacks the reported fall in impact (E2) with weight 0.5, which leaves E2 unaccepted under grounded semantics. The quality argument therefore drops out, but the conclusion keeps support 0.80 through the first argument. That is the useful finding here: someone who believes Butler and someone who believes the re-analysis can still agree on the decision.

The objection that incentives work (X1) is supported by the very evidence on counts, and it is true as far as it goes. It is answered by the definition of quality (D1), not by doubting the evidence: more Q1 articles is not what the faculty said it wanted.

<!-- BEGIN GENERATED: xai-university-management -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.80, against 0.00 with no premise established; Shapley values):
  - F1 +0.85 — Proposal (hypothetical): a cash bonus for each article in a first-quartile journal, paid per article and per author
  - E1 -0.05 — After Australia tied funding to publication counts, its share of indexed publications rose by about a quarter (Butler 2003)

**Why this conclusion and not the alternative (contrast).**
- C1 (0.80) rather than objection X1 (0.20) against C1: it is answered by D1.
- C1 (0.80) rather than objection E3 (0.80) against E2: it is weak (base 0.80) but unanswered.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-university-management -->
