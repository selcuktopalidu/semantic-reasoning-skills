# Example: four more beds, or half a day off every stay?

Skill: `hospital-management` · Graph: [graphs/hospital-management.json](graphs/hospital-management.json)

## Question

Ward 7 of a hypothetical hospital has 40 beds, takes 8 emergency admissions a day and keeps patients 4.5 days on average. Emergency patients wait too long for a bed. Option A adds four beds, which needs about five more nursing posts and capital. Option B brings the mean stay down to 4.0 days by discharging before noon and at weekends, without changing clinical criteria. Which should the hospital do?

## The queueing arithmetic

Offered load is admissions times length of stay (Little's law); the chance of waiting and the mean wait come from the Erlang C formula, with beds as servers.

| | beds | offered load | occupancy | P(wait for a bed) | mean wait, all patients | mean wait, those who wait |
|---|---|---|---|---|---|---|
| now | 40 | 8 × 4.5 = 36 | 90 % | 0.41 | 11.1 h | 27.0 h |
| A: four more beds | 44 | 36 | 82 % | 0.14 | 1.9 h | 13.5 h |
| B: stays of 4.0 days | 40 | 8 × 4.0 = 32 | 80 % | 0.12 | 1.5 h | 12.0 h |

## Answer

Try option B first, with 30-day readmissions watched as a counter-measure, and add beds only if B fails to bring waits down (support 0.70).

At 90 % occupancy the ward is past the point where bed crises become frequent. Simulation work puts that point at about 85 % (Bagust, Place & Posnett 1999), and the model agrees: 41 % of emergency patients wait for a bed, and those who wait wait more than a day. Either option brings occupancy to about 80 % and the mean wait under two hours. They do it at very different prices. A needs capital and five nursing posts, which may take months to fill. B needs a change in when patients leave, not in whether they are ready to, and it can be undone quickly if it goes wrong.

The obvious risk of B is that patients go home too early. B moves discharge times and weekend discharges and leaves the clinical criteria alone, and readmissions are tracked weekly with a stop rule, so that risk is watched rather than assumed away.

The numbers rest on a simple model: arrivals at random, stays with an exponential spread, no transfers. Real admissions peak in the afternoon, and real stays are skewed. A simulation with the ward's hourly arrival profile and its actual length-of-stay distribution would refine both options before anyone plans capacity on them. The pilot itself should run for 12 weeks and be read as an interrupted time series.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-hospital-management -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Add four beds, or shorten stays by<br/>half a day?"}
    F1["<b>F1</b> Ward 7 (hypothetical): 40 beds, 8<br/>emergency admissions a day, mean<br/>length of stay 4.5 days (12 months<br/>to Oct 2026)"]
    A1>"<b>A1</b> M/M/c model: Poisson arrivals,<br/>exponential stays, beds as<br/>servers, no transfers out"]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> At 90% occupancy, 41% of emergency<br/>patients wait for a bed, 27 hours<br/>on average among those who wait<br/><i>v 1.00</i>")
    E1[/"<b>E1</b> Bed-crisis risk rises sharply once<br/>average occupancy exceeds about<br/>85% (Bagust, Place & Posnett 1999)<br/><i>p 0.90</i>"/]
    F2["<b>F2</b> Option A: four more beds, needing<br/>about five more nursing posts and<br/>capital"]
    F3["<b>F3</b> Option B: mean stay of 4.0 days by<br/>discharging before noon and at<br/>weekends, with clinical criteria<br/>unchanged"]
    I2(("Calc · v 1.00"))
    K2("<b>K2</b> Option B cuts waits about as much<br/>as option A (mean wait 1.5 h<br/>against 1.9 h)<br/><i>v 1.00</i>")
    R1[["<b>R1</b> When options have similar effects,<br/>try the cheaper and reversible one<br/>first, and pair it with a measure<br/>of harm"]]
    I3(("DMP · s 0.90 · v 0.90"))
    C1(["<b>C1</b> Try option B first, with 30-day<br/>readmissions as a counter-measure;<br/>add beds only if B fails to cut<br/>waits<br/><i>v 0.70</i>"])
    X1[/"<b>X1</b> Shorter stays may send patients<br/>home too early and raise<br/>readmissions<br/><i>μ 0.40</i>"\]
    E2[/"<b>E2</b> Option B moves discharge times and<br/>weekend discharges, not clinical<br/>criteria; readmissions are tracked<br/>weekly with a stop rule<br/><i>p 0.90</i>"/]
    G1("<b>G1</b> ? Hourly arrival profile and the<br/>real length-of-stay distribution,<br/>to check the M/M/c model by<br/>simulation")
    T1[\"<b>T1</b> Run option B for 12 weeks; track<br/>bed waits, occupancy and 30-day<br/>readmissions weekly as an<br/>interrupted time series"/]
    F1 --> I1
    A1 --> I1
    I1 ==> K1
    E1 -->|supports| K1
    F1 --> I2
    F2 --> I2
    F3 --> I2
    A1 --> I2
    I2 ==> K2
    K1 --> I3
    K2 --> I3
    R1 --> I3
    I3 ==> C1
    X1 -.->|attacks| C1
    E2 -.->|attacks 0.70| X1
    G1 -->|would test| A1
    T1 -->|implements| C1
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
    class F1,F2,F3 fact
    class A1 assumption
    class I1,I2,I3 inference
    class K1,K2 claim
    class E1,E2 evidence
    class R1 rule
    class C1 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 13,14 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-hospital-management -->

<!-- BEGIN GENERATED: check-hospital-management -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Try option B first, with 30-day readmissions as a counter-measure; add beds only if B fails to cut waits | 0.70 | IN |
<!-- END GENERATED: check-hospital-management -->

## How and why

Both calculations are deduction from stated inputs, so their claims carry support 1.00; the model behind them is not hidden but drawn as an assumption (A1), and the gap G1 names the data that would test it. The published finding on 85 % occupancy enters as support for K1, not as a premise: the decision does not depend on it, but it tells the reader that the model's alarm is not an artefact.

The choice between A and B is the one step that is not arithmetic. It applies a rule of good practice: when two options do about the same, try the cheaper and reversible one first and pair it with a measure of harm. That rule is a default, so the step has strength 0.9.

The conclusion lands at 0.70 because the readmission objection (X1, μ 0.4) is answered only in part. Keeping clinical criteria fixed and watching readmissions does not prove that no one will go home too early; it makes it likely that anyone who does will be noticed.

<!-- BEGIN GENERATED: xai-hospital-management -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.70, against 0.00 with no premise established; Shapley values):
  - F1 +0.18 — Ward 7 (hypothetical): 40 beds, 8 emergency admissions a day, mean length of stay 4.5 days (12 months to Oct 2026)
  - A1 +0.18 — M/M/c model: Poisson arrivals, exponential stays, beds as servers, no transfers out
  - F2 +0.18 — Option A: four more beds, needing about five more nursing posts and capital
  - F3 +0.18 — Option B: mean stay of 4.0 days by discharging before noon and at weekends, with clinical criteria unchanged
  - X1 -0.04 — Shorter stays may send patients home too early and raise readmissions
  - E2 +0.02 — Option B moves discharge times and weekend discharges, not clinical criteria; readmissions are tracked weekly with a stop rule

**Why this conclusion and not the alternative (contrast).**
- C1 (0.70) rather than objection X1 (0.30) against C1: it is answered by E2.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if A1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F3 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-hospital-management -->
