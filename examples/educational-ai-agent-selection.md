# Example: an AI tutor that teaches rather than answers

Skill: `educational-ai-agent-selection` · Graph: [graphs/educational-ai-agent-selection.json](graphs/educational-ai-agent-selection.json)

## Question

A school district wants an AI agent for secondary-school mathematics and has three candidates (all hypothetical). Agent A is a general chat assistant that gives complete solutions on request. Agent B asks students to try first, gives graded hints and checks work against teacher-written solutions. Agent C works only in English, stores data outside the country and offers no data-processing agreement. Students liked A best in trial sessions. Which agent should the district pilot?

## Gates and scores

| | Agent A | Agent B | Agent C |
|---|---|---|---|
| data gate (KVKK, GDPR) | agreement offered | agreement offered | fails as offered |
| design, by analogy to published trials | answers freely: likely to harm learning without the tool | try-first hints: the design that helped | — |
| errors on 200 curriculum items | 6 % | 2 % | — |
| weighted score (teacher panel's weights) | 0.450 | 0.784 | not scored |

## Answer

Pilot Agent B in a randomised design, leave Agent A out, and reconsider Agent C only if its vendor offers a data-processing agreement and lawful safeguards for transfers abroad (support 0.70).

The district's measure of value is learning that lasts when the tool is taken away, shown on unassisted tests. On that measure the design of the agent matters more than its fluency. In a randomised trial with nearly a thousand Turkish high-school mathematics students, an unrestricted GPT-4 assistant raised scores during assisted practice, but students who had used it did worse once access was removed; a version with teacher-designed safeguards largely avoided that harm (Bastani et al. 2025). Agent A behaves like the unrestricted version, in a very similar setting. Agent B shares the try-first, hint-based design of the tutors that helped in that trial and in a randomised trial in a university physics course (Kestin et al. 2025). Neither study tested these products, so both comparisons are analogies, and the graph weighs them as such.

Agent C never reaches the comparison: a tool that processes pupils' data abroad without a data-processing agreement fails the legal gate, however good its evidence. On the panel's criteria B scores 0.784 and A 0.450. A would come out ahead only if student acceptance carried more than 61 % of the weight, which would amount to choosing the tool students like over the tool that teaches.

That students preferred A is worth knowing, and worth watching in the pilot, but it is not the measure the district set. The pilot should run in 16 classes for 8 weeks, half of them with B, with unassisted tests at the end and again four weeks later. Teachers should review samples of transcripts every week, a named data controller should be responsible, and families should be able to opt out.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-educational-ai-agent-selection -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Which AI agent should the district<br/>pilot for secondary-school<br/>mathematics?"}
    D1[\"<b>D1</b> Educational value: learning that<br/>lasts when the tool is taken away,<br/>measured on unassisted tests, not<br/>task completion or how much …"\]
    F1["<b>F1</b> Agent A: a general chat assistant<br/>that gives complete solutions on<br/>request; a data-processing<br/>agreement is offered"]
    F2["<b>F2</b> Agent B: a tutor that asks<br/>students to try first, gives<br/>graded hints and checks work<br/>against teacher-written solutions …"]
    F3["<b>F3</b> Agent C: English only, stores data<br/>outside the country, no<br/>data-processing agreement offered"]
    R1[["<b>R1</b> A tool that processes pupils'<br/>personal data needs a lawful<br/>basis, a data-processing agreement<br/>and lawful safeguards for any …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> Agent C fails the data gate as<br/>offered<br/><i>v 1.00</i>")
    E1[/"<b>E1</b> Field experiment with nearly 1,000<br/>Turkish high-school students:<br/>unrestricted GPT-4 access raised<br/>practice scores but lowered exam …<br/><i>p 0.90</i>"/]
    E2[/"<b>E2</b> Randomised trial in a university<br/>physics course: students learned<br/>more, in less time, with an AI<br/>tutor built on research-based …<br/><i>p 0.85</i>"/]
    I2(("Ana · s 0.75 · v 0.75"))
    K2("<b>K2</b> Agent A is likely to lift practice<br/>scores while harming unassisted<br/>learning<br/><i>v 0.75</i>")
    I3(("Ana · s 0.70 · v 0.70"))
    K3("<b>K3</b> Agent B shares the design that<br/>helped learning in both studies<br/><i>v 0.70</i>")
    F4["<b>F4</b> Local check on 200 curriculum<br/>items: Agent A erred on 6%, Agent<br/>B on 2%"]
    A1>"<b>A1</b> Weights agreed by the teacher<br/>panel: learning evidence 0.25,<br/>pedagogy 0.20, accuracy 0.15,<br/>teacher control 0.12, equity and …"]
    I4(("Calc · v 0.70"))
    K4("<b>K4</b> B ranks first (0.784 against<br/>0.450); A would lead only if<br/>student acceptance carried more<br/>than 0.61 of the weight<br/><i>v 0.70</i>")
    I5(("DMP · s 0.90 · v 0.70"))
    C1(["<b>C1</b> Pilot Agent B with a randomised<br/>design; exclude Agent A;<br/>reconsider Agent C only if it<br/>offers a data-processing agreement …<br/><i>v 0.70</i>"])
    X1[/"<b>X1</b> Students liked Agent A best in<br/>trial sessions<br/><i>μ 0.60</i>"\]
    X2[/"<b>X2</b> Agent C's vendor cites the<br/>strongest published evidence<br/><i>μ 0.50</i>"\]
    G1("<b>G1</b> ? No study yet in this district's<br/>language, curriculum and age group")
    T1[\"<b>T1</b> Randomised pilot: 16 classes for 8<br/>weeks, half with Agent B;<br/>unassisted tests at the end and<br/>again four weeks later"/]
    T2[\"<b>T2</b> Governance: teachers review<br/>samples of transcripts weekly; a<br/>named data controller; families<br/>can opt out"/]
    F3 --> I1
    R1 --> I1
    I1 ==> K1
    F1 --> I2
    E1 --> I2
    I2 ==> K2
    F2 --> I3
    E1 --> I3
    E2 --> I3
    I3 ==> K3
    K2 --> I4
    K3 --> I4
    F4 --> I4
    A1 --> I4
    I4 ==> K4
    K1 --> I5
    K4 --> I5
    D1 --> I5
    I5 ==> C1
    X1 -.->|attacks| C1
    D1 -.->|attacks 0.80| X1
    X2 -.->|attacks| C1
    R1 -.->|attacks 0.90| X2
    G1 -->|closed by| T1
    T1 -->|implements| C1
    T2 -->|condition| C1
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
    class F1,F2,F3,F4 fact
    class R1 rule
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3,K4 claim
    class E1,E2 evidence
    class A1 assumption
    class C1 conclusion
    class X1,X2 objection
    class G1 gap
    class T1,T2 action
    linkStyle 19,20,21,22 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-educational-ai-agent-selection -->

<!-- BEGIN GENERATED: check-educational-ai-agent-selection -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Pilot Agent B with a randomised design; exclude Agent A; reconsider Agent C only if it offers a data-processing agreement and lawful transfer safeguards | 0.70 | IN |
<!-- END GENERATED: check-educational-ai-agent-selection -->

## How and why

The graph separates three kinds of reasoning that are often mixed. The data gate is a rule applied by subsumption, so it is all or nothing and comes first. The published trials reach the district through analogy, with strengths of 0.75 and 0.70 that say how close each agent's design and setting are to what was studied. The ranking is arithmetic on the panel's weights, which are drawn as an assumption, together with a sensitivity check that shows how far the weights would have to move to change the answer.

Two objections are answered by different kinds of node. The students' preference for A is answered by the definition of value (D1): it is true, and it is not what the district is measuring. The claim that C has the best evidence is answered by the gate (R1): evidence cannot buy a way past a legal requirement.

The conclusion's 0.70 comes from the analogy for B. No study has yet tested this kind of tutor in this district's language, curriculum and age group, which is why the answer is a randomised pilot with a delayed test, not a purchase.

<!-- BEGIN GENERATED: xai-educational-ai-agent-selection -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.70, against 0.00 with no premise established; Shapley values):
  - F1 +0.10 — Agent A: a general chat assistant that gives complete solutions on request; a data-processing agreement is offered
  - F2 +0.10 — Agent B: a tutor that asks students to try first, gives graded hints and checks work against teacher-written solutions; a data-processing agreement is offered
  - F3 +0.10 — Agent C: English only, stores data outside the country, no data-processing agreement offered
  - E1 +0.10 — Field experiment with nearly 1,000 Turkish high-school students: unrestricted GPT-4 access raised practice scores but lowered exam scores once access was removed; a version with tutoring safeguards largely avoided the harm
  - E2 +0.10 — Randomised trial in a university physics course: students learned more, in less time, with an AI tutor built on research-based pedagogy than in an active-learning class
  - F4 +0.10 — Local check on 200 curriculum items: Agent A erred on 6%, Agent B on 2%
  - A1 +0.10 — Weights agreed by the teacher panel: learning evidence 0.25, pedagogy 0.20, accuracy 0.15, teacher control 0.12, equity and access 0.10, cost 0.08, student acceptance 0.10

**Why this conclusion and not the alternative (contrast).**
- C1 (0.70) rather than objection X1 (0.20) against C1: it is answered by D1.
- C1 (0.70) rather than objection X2 (0.10) against C1: it is answered by R1.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if E2 falls below 0.50 (now 0.85; a change of 0.35).
- C1 would no longer be accepted if E1 falls below 0.50 (now 0.90; a change of 0.40).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-educational-ai-agent-selection -->
