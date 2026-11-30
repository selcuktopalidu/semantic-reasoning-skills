# Example: a deregistration that counted frozen semesters

Skill: `administrative-law-reasoning` · Graph: [graphs/administrative-law-reasoning.json](graphs/administrative-law-reasoning.json)

## Question

On 16 November 2026 a rectorate notified a doctoral student, Ms A.K., that her registration was cancelled because she had exceeded the maximum study period of 12 semesters. She has been enrolled for 12 semesters, but the Institute Board approved a registration freeze for two of them. The graduate regulation says that frozen semesters do not count and that deregistration is decided by the Institute Board; the act was signed by a vice-rector and cites no delegation. (The student, the university and the regulation's articles are hypothetical.) Is the act lawful, and what should she do?

## The five elements

| element | what is asked | finding |
|---|---|---|
| competence (*yetki*) | Did the authority that acted hold the power? | defect: the regulation gives the power to the Institute Board, and no delegation is cited (support 0.70) |
| form (*şekil*) | Were the required procedure and form followed? | not in issue on these facts |
| cause (*sebep*) | Do the facts the act relies on exist? | defect: 12 − 2 = 10 counted semesters, below the maximum (support 0.95) |
| subject matter (*konu*) | Is the effect one the law allows? | no separate defect: deregistration is lawful once its conditions are met |
| purpose (*maksat*) | Was the power used for the aim it serves? | no evidence of misuse |

## Answer

The act is unlawful and should be annulled (support 0.95). Its ground does not exist: the two frozen semesters do not count, so she has used 10 of her 12. That defect alone is enough under Art. 2(1)(a) of the Administrative Procedure Law (İYUK).

There is probably a second defect. The regulation gives the power to deregister to the Institute Board, but a vice-rector signed the act and cited no delegation. A power can be delegated only where the law allows it, and nothing in the act suggests that it was. The file might still hold a delegation decision, so this ground is weaker (0.70) and the court should be asked to order the file.

The administration may answer that academic matters fall within its discretion. That does not reach this case: whether a period fixed by a regulation has run is a bound question, which courts review in full (Constitution Art. 125).

She should also ask for a stay of execution (support 0.80). The two conditions in İYUK Art. 27(2) appear to be met: the unlawfulness is plain on the documents, and deregistration ends her stipend and laboratory access before a thesis defence set for February 2027, harm that would be difficult to repair. Granting a stay is the court's judgement, which is why this conclusion is a default rather than a certainty.

The deadline is fixed (support 1.00). The 60 days run from the day after notification and end on Friday 15 January 2027, a working day. The action, with the stay request, should be filed before then, with the freeze approvals attached.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-administrative-law-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is the deregistration lawful, and<br/>what should the student do?"}
    F1["<b>F1</b> Notified on 16 Nov 2026: the<br/>rectorate cancels Ms A.K.'s<br/>registration for exceeding the<br/>maximum doctoral period of 12 …"]
    F2[/"<b>F2</b> She has been enrolled for 12<br/>semesters, two of them under a<br/>registration freeze approved by<br/>the Institute Board in 2023-24<br/><i>p 0.95</i>"/]
    R1[["<b>R1</b> Graduate regulation<br/>(hypothetical), Art. X: semesters<br/>of an approved registration freeze<br/>do not count towards the maximum …"]]
    I1(("Calc · v 0.95"))
    K1("<b>K1</b> The ground of the act does not<br/>exist: she has used 10 of 12<br/>semesters<br/><i>v 0.95</i>")
    R2[["<b>R2</b> Graduate regulation<br/>(hypothetical), Art. Y:<br/>deregistration is decided by the<br/>Institute Board"]]
    F3["<b>F3</b> The act was signed by a<br/>vice-rector and cites no<br/>delegation"]
    I2(("Sub · v 1.00"))
    K2("<b>K2</b> Competence defect: the act was<br/>taken by an authority the<br/>regulation does not empower<br/><i>v 0.70</i>")
    X1[/"<b>X1</b> The rectorate may hold a<br/>delegation from the Institute<br/>Board<br/><i>μ 0.40</i>"\]
    E1[/"<b>E1</b> No delegation is cited in the act,<br/>and a power can be delegated only<br/>where the law allows it<br/><i>p 0.90</i>"/]
    G1("<b>G1</b> ? Whether any delegation decision<br/>exists; request the file")
    R3[["<b>R3</b> İYUK Art. 2(1)(a): an act unlawful<br/>in competence, form, cause,<br/>subject matter or purpose is<br/>annulled"]]
    I3(("MP · v 0.95"))
    I4(("MP · v 0.70"))
    C1(["<b>C1</b> The deregistration is unlawful and<br/>should be annulled: its ground<br/>does not exist, and the authority<br/>that took it lacked competence …<br/><i>v 0.95</i>"])
    X2[/"<b>X2</b> Academic decisions fall within the<br/>administration's discretion<br/><i>μ 0.30</i>"\]
    R4[["<b>R4</b> Constitution Art. 125: courts<br/>review legality; whether a<br/>statutory period has run is a<br/>bound question, not a matter of …"]]
    R5[["<b>R5</b> Constitution Art. 125 and İYUK<br/>Art. 27(2): a stay needs both harm<br/>difficult or impossible to repair<br/>and manifest unlawfulness"]]
    F4["<b>F4</b> Deregistration ends her stipend<br/>and laboratory access; her thesis<br/>defence is set for February 2027"]
    I5(("DMP · s 0.80 · v 0.80"))
    C2(["<b>C2</b> A stay of execution should be<br/>requested; both conditions appear<br/>to be met<br/><i>v 0.80</i>"])
    R6[["<b>R6</b> İYUK Arts. 7-8: 60 days from the<br/>day after written notification; a<br/>last day on a holiday moves to the<br/>next working day"]]
    I6(("Calc · v 1.00"))
    C3(["<b>C3</b> The action must be filed by Friday<br/>15 January 2027<br/><i>v 1.00</i>"])
    T1[\"<b>T1</b> File an annulment action with a<br/>request for a stay before 15<br/>January 2027, attaching the freeze<br/>approvals, and ask the court to …"/]
    F2 --> I1
    R1 --> I1
    I1 ==> K1
    R2 --> I2
    F3 --> I2
    I2 ==> K2
    X1 -.->|attacks| K2
    E1 -.->|attacks 0.70| X1
    G1 -->|would settle| K2
    K1 --> I3
    R3 --> I3
    I3 ==> C1
    K2 --> I4
    R3 --> I4
    I4 ==> C1
    F1 -->|states the ground tested in| K1
    X2 -.->|attacks| C1
    R4 -.->|attacks| X2
    F4 --> I5
    K1 --> I5
    R5 --> I5
    I5 ==> C2
    F1 --> I6
    R6 --> I6
    I6 ==> C3
    T1 -->|acts on| C1
    T1 -->|meets| C3
    C1 -.->|answers| Q1
    C2 -.->|answers| Q1
    C3 -.->|answers| Q1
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
    class F1,F3,F4 fact
    class F2,E1 evidence
    class R1,R2,R3,R4,R5,R6 rule
    class I1,I2,I3,I4,I5,I6 inference
    class K1,K2 claim
    class X1,X2 objection
    class G1 gap
    class C1,C2,C3 conclusion
    class T1 action
    linkStyle 6,7,16,17 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-administrative-law-reasoning -->

<!-- BEGIN GENERATED: check-administrative-law-reasoning -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: The deregistration is unlawful and should be annulled: its ground does not exist, and the authority that took it lacked competence unless a delegation is shown | 0.95 | IN |
| C2: A stay of execution should be requested; both conditions appear to be met | 0.80 | IN |
| C3: The action must be filed by Friday 15 January 2027 | 1.00 | IN |
<!-- END GENERATED: check-administrative-law-reasoning -->

## How and why

The five elements give the graph its shape: each element is tested against its own rule, and each defect is a separate route to annulment. Two routes make the conclusion robust. Even if a delegation turned up and the competence defect fell away, the cause defect would carry the annulment on its own; the counterfactual below confirms that no single premise, changed alone, overturns it.

The cause defect is arithmetic on documents, so it is close to certain; what keeps it below 1 is the small doubt that the freeze approvals are what they appear to be (p 0.95). The competence defect is a subsumption under the regulation, but it is attacked by the possibility of a delegation (X1). The absence of any delegation in the act answers that objection only in part (weight 0.7), and the gap G1 names what would settle it.

Three conclusions answer the question because the student needs three things: whether she will win, whether she can keep her place in the meantime, and by when she must act. The deadline is pure computation, and it is the one place where an error would be fatal, which is why its formula is shown in full.

<!-- BEGIN GENERATED: xai-administrative-law-reasoning -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.95, against 0.00 with no premise established; Shapley values):
  - F2 +0.57 — She has been enrolled for 12 semesters, two of them under a registration freeze approved by the Institute Board in 2023-24
  - F3 +0.45 — The act was signed by a vice-rector and cites no delegation
  - X1 -0.08 — The rectorate may hold a delegation from the Institute Board
  - E1 +0.01 — No delegation is cited in the act, and a power can be delegated only where the law allows it
- C2 (0.80, against 0.00 with no premise established; Shapley values):
  - F2 +0.40 — She has been enrolled for 12 semesters, two of them under a registration freeze approved by the Institute Board in 2023-24
  - F4 +0.40 — Deregistration ends her stipend and laboratory access; her thesis defence is set for February 2027
- C3 (1.00, against 0.00 with no premise established; Shapley values):
  - F1 +1.00 — Notified on 16 Nov 2026: the rectorate cancels Ms A.K.'s registration for exceeding the maximum doctoral period of 12 semesters

**Why this conclusion and not the alternative (contrast).**
- C1 (0.95) rather than objection X2 (0.00) against C1: it is answered by R4.
- C1 (0.95) rather than objection X1 (0.30) against K2: it is answered by E1.

**Smallest change that would flip it (counterfactual).**
- No single premise, changed on its own, would overturn C1: it rests on independent lines of support or on background rules only.
- C2 would no longer be accepted if F2 falls below 0.50 (now 0.95; a change of 0.45).
- C2 would no longer be accepted if F4 falls below 0.50 (now 1.00; a change of 0.50).
- C3 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-administrative-law-reasoning -->
