# Example: are Company X's earnings of high quality?

Skill: `financial-reasoning` · Graph: [graphs/financial-reasoning.json](graphs/financial-reasoning.json)

## Question

Company X reports revenue up 20 % and net income up 30 %, but operating cash flow has been negative for two years and receivables grew 60 %. Are the earnings of high quality? (Hypothetical figures: revenue 100 → 120, net income 10 → 13, operating cash flow −2 and −4, receivables 20 → 32, average total assets 150.)

## Answer

Likely not. Reported profit is not turning into cash: accruals are 17, or 11.3 % of average assets, and days sales outstanding rose from 73 to 97. The usual defence, that growth ties up working capital, is weak here because receivables grew three times as fast as sales. What the graph cannot yet say is why: aggressive revenue recognition, slower-paying customers and deliberately longer terms all remain open (posteriors 0.38, 0.29 and 0.33), and the receivables ageing, the allowance for doubtful accounts and the revenue-recognition note would separate them. Supported to degree 0.70. Analysis, not investment advice.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-financial-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Are Company X's earnings of high<br/>quality?"}
    E1[/"<b>E1</b> Revenue 100 → 120 (+20 %); net<br/>income 10 → 13 (+30 %)"/]
    E2[/"<b>E2</b> Operating cash flow −2 and then −4"/]
    E3[/"<b>E3</b> Trade receivables 20 → 32 (+60 %)"/]
    F1["<b>F1</b> Average total assets are 150"]
    D1[\"<b>D1</b> High accruals: μ = 0 at accruals<br/>of 2 % of average assets, rising<br/>linearly to 1 at 10 %"\]
    R1[["<b>R1</b> Profits that persistently fail to<br/>turn into operating cash (high<br/>accruals) signal low earnings<br/>quality"]]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> Days sales outstanding rose from<br/>73 to 97 days<br/><i>v 1.00</i>")
    I2(("Calc · v 1.00"))
    K2("<b>K2</b> Accruals are 17, or 11.3 % of<br/>average assets: fully 'high' under<br/>D1<br/><i>v 1.00</i>")
    I3(("DMP · s 0.90 · v 0.70"))
    C1(["<b>C1</b> Earnings quality is low: reported<br/>profit is not turning into cash,<br/>and the cause is not yet<br/>established<br/><i>v 0.70</i>"])
    X1[/"<b>X1</b> Fast-growing firms naturally build<br/>working capital, so negative cash<br/>flow may be temporary<br/><i>μ 0.50</i>"\]
    F2["<b>F2</b> Receivables grew three times as<br/>fast as revenue (60 % against 20<br/>%)"]
    H1{{"<b>H1</b> Aggressive revenue recognition<br/><i>prior 0.25</i>"}}
    H2{{"<b>H2</b> Customers paying more slowly or<br/>weakening credit quality<br/><i>prior 0.35</i>"}}
    H3{{"<b>H3</b> Deliberately longer payment terms<br/>to win growth<br/><i>prior 0.40</i>"}}
    G1("<b>G1</b> ? Receivables ageing, allowance<br/>for doubtful accounts,<br/>revenue-recognition note and<br/>customer terms would separate H1 …")
    T1[\"<b>T1</b> Request the ageing schedule and<br/>the revenue-recognition note;<br/>compare DSO with peers"/]
    E1 --> I1
    E3 --> I1
    I1 ==> K1
    E1 --> I2
    E2 --> I2
    F1 --> I2
    D1 --> I2
    I2 ==> K2
    K1 --> I3
    K2 --> I3
    R1 --> I3
    I3 ==> C1
    X1 -.->|undercuts| I3
    F2 -.->|attacks 0.70| X1
    K1 -->|for| H1
    K1 -->|for| H2
    K1 -->|for| H3
    K2 -->|for| H1
    K2 -->|for| H2
    K2 -->|for| H3
    H1 -->|possible cause| C1
    G1 -->|would locate the cause| C1
    T1 -->|closes| G1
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
    class E1,E2,E3 evidence
    class F1,F2 fact
    class D1 definition
    class R1 rule
    class I1,I2,I3 inference
    class K1,K2 claim
    class C1 conclusion
    class X1 objection
    class H1,H2,H3 hypothesis
    class G1 gap
    class T1 action
    linkStyle 12,13 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-financial-reasoning -->

<!-- BEGIN GENERATED: check-financial-reasoning -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Earnings quality is low: reported profit is not turning into cash, and the cause is not yet established | 0.70 | IN |

| hypothesis | prior | posterior |
|---|---|---|
| H1: Aggressive revenue recognition | 0.25 | 0.384 |
| H2: Customers paying more slowly or weakening credit quality | 0.35 | 0.288 |
| H3: Deliberately longer payment terms to win growth | 0.40 | 0.329 |
<!-- END GENERATED: check-financial-reasoning -->

## How and why

The numbers come first and are computed, not narrated: the collection period and the accruals are steps with their formulas attached, and "high accruals" is a vague predicate with an explicit membership function (D1), so 11.3 % of assets counts fully as high rather than as an adjective. The judgment about quality applies a well-established empirical regularity (R1, after Sloan 1996) defeasibly, which is why its step has strength 0.9 and can be undercut.

The working-capital objection (X1) is the strongest case for the company, and it is not dismissed: it is answered in part by a fact computed from the same statements (F2), which leaves it at 0.30 and the conclusion at 0.70. Explaining the anomaly is a separate question, handled as competing hypotheses in one group. The evidence leans slightly towards aggressive recognition because high accruals with negative cash flow are more typical of it, but no hypothesis dominates, and the answer says so instead of picking one.

<!-- BEGIN GENERATED: xai-financial-reasoning -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.70, against 0.00 with no premise established; Shapley values):
  - E1 +0.18 — Revenue 100 → 120 (+20 %); net income 10 → 13 (+30 %)
  - E2 +0.18 — Operating cash flow −2 and then −4
  - E3 +0.18 — Trade receivables 20 → 32 (+60 %)
  - F1 +0.18 — Average total assets are 150
  - X1 -0.05 — Fast-growing firms naturally build working capital, so negative cash flow may be temporary
  - F2 +0.03 — Receivables grew three times as fast as revenue (60 % against 20 %)

**Why this conclusion and not the alternative (contrast).**
- C1 (0.70) rather than objection X1 (0.30) against I3: it is answered by F2.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if E1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if E2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if E3 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-financial-reasoning -->
