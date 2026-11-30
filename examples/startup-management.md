# Example: two segments and twelve months of runway

Skill: `startup-management` · Graph: [graphs/startup-management.json](graphs/startup-management.json)

## Question

A hypothetical SaaS start-up has $1.2M in cash and a net burn of $100k a month. It sells to small businesses (410 customers over the last year: $100 a month per account, 80 % gross margin, 6 % monthly churn, $1,200 to acquire a customer) and to mid-market firms (24 customers over nine months: $600 a month, 80 % margin, 1.5 % monthly churn, $9,000 to acquire). Where should it focus, and does focus fix its cash position?

## Unit economics

Lifetime value is monthly gross margin per account divided by monthly churn; payback is acquisition cost divided by monthly gross margin.

| | small businesses | mid-market | mid-market, churn doubled |
|---|---|---|---|
| gross margin per account, monthly | $80 | $480 | $480 |
| lifetime value | $1,333 | $32,000 | $16,000 |
| LTV ÷ CAC | 1.11 | 3.56 | 1.78 |
| months to pay back CAC | 15 | 18.75 | 18.75 |

Runway is $1.2M ÷ $100k = 12 months; at a burn of $70k it would be about 17 months.

## Answer

Focus on mid-market customers and stop paying to acquire small businesses (support 0.70). But focus does not fix the cash position: cut the burn to about $70k a month and open bridge-financing talks now (support 0.85).

A small-business customer returns barely more than it costs to win: an LTV to CAC ratio of 1.11 leaves nothing to pay for product, support or overheads. Mid-market customers return 3.56 times their cost. The mid-market figure rests on only 24 customers over nine months, so its churn rate is uncertain; but even at twice that churn the ratio is 1.78, still well ahead of small businesses. The ranking holds even if the exact figure does not.

The trap is timing. A mid-market customer takes 18.75 months to pay back its acquisition cost, and the company has 12 months of cash. Every mid-market deal improves the business and worsens the bank balance for a year and a half. Raising money takes months, so the time to cut costs and start talking to investors is now, not when the runway is short.

Retention beyond nine months and the length of the mid-market sales cycle are the missing numbers. Re-estimate churn and acquisition cost every month, and review the focus after the next three cohorts.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-startup-management -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Which segment should the startup<br/>focus on, and does focus fix its<br/>cash position?"}
    F1["<b>F1</b> Cash $1.2M; net burn $100k a month<br/>(Oct 2026)"]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> Runway is 12 months<br/><i>v 1.00</i>")
    F2["<b>F2</b> Small businesses: ARPA $100 a<br/>month, gross margin 80%, churn 6%<br/>a month, CAC $1,200 (last 12<br/>months, 410 customers)"]
    F3["<b>F3</b> Mid-market: ARPA $600 a month,<br/>gross margin 80%, churn 1.5% a<br/>month, CAC $9,000 (24 customers<br/>over 9 months)"]
    I2(("Calc · v 1.00"))
    K2("<b>K2</b> Only the mid-market segment has<br/>healthy unit economics (LTV/CAC<br/>3.56 against 1.11)<br/><i>v 0.70</i>")
    R1[["<b>R1</b> LTV/CAC must be well above 1 to<br/>pay for overheads; about 3 is a<br/>common benchmark, not a law"]]
    I3(("DMP · s 0.90 · v 0.70"))
    C1(["<b>C1</b> Focus acquisition on mid-market<br/>customers and stop paid<br/>acquisition of small businesses<br/><i>v 0.70</i>"])
    X1[/"<b>X1</b> The mid-market churn rate rests on<br/>only 24 customers over nine months<br/><i>μ 0.60</i>"\]
    I4(("Calc · v 1.00"))
    K3("<b>K3</b> Even at twice the churn,<br/>mid-market LTV/CAC (1.78) stays<br/>above the small-business figure<br/>(1.11)<br/><i>v 1.00</i>")
    I5(("Calc · v 1.00"))
    K4("<b>K4</b> Mid-market payback (18.75 months)<br/>is longer than the runway (12<br/>months)<br/><i>v 1.00</i>")
    R2[["<b>R2</b> Raise money or cut costs well<br/>before the runway ends;<br/>fundraising takes months"]]
    I6(("DMP · s 0.85 · v 0.85"))
    C2(["<b>C2</b> Focus alone does not fix cash: cut<br/>burn to about $70k a month (runway<br/>about 17 months) and open<br/>bridge-financing talks now<br/><i>v 0.85</i>"])
    G1("<b>G1</b> ? Mid-market retention beyond nine<br/>months and the length of its sales<br/>cycle")
    T1[\"<b>T1</b> Re-estimate mid-market churn and<br/>CAC each month; review the focus<br/>decision after the next three<br/>cohorts"/]
    F1 --> I1
    I1 ==> K1
    F2 --> I2
    F3 --> I2
    I2 ==> K2
    K2 --> I3
    R1 --> I3
    I3 ==> C1
    X1 -.->|attacks| K2
    F3 --> I4
    I4 ==> K3
    K3 -.->|attacks 0.70| X1
    K1 --> I5
    F3 --> I5
    I5 ==> K4
    K4 --> I6
    R2 --> I6
    I6 ==> C2
    G1 -->|would settle| X1
    T1 -->|checks| C1
    C1 -.->|answers| Q1
    C2 -.->|answers| Q1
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
    class I1,I2,I3,I4,I5,I6 inference
    class K1,K2,K3,K4 claim
    class R1,R2 rule
    class C1,C2 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 8,11 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-startup-management -->

<!-- BEGIN GENERATED: check-startup-management -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Focus acquisition on mid-market customers and stop paid acquisition of small businesses | 0.70 | IN |
| C2: Focus alone does not fix cash: cut burn to about $70k a month (runway about 17 months) and open bridge-financing talks now | 0.85 | IN |
<!-- END GENERATED: check-startup-management -->

## How and why

Everything numerical in this case is a computation, so the computed claims carry support 1.00, and the uncertainty lives where it belongs, in the inputs. The two judgements are drawn as defaults. One applies the LTV ÷ CAC rule of thumb, which is a benchmark and not a law. The other says that raising money takes months, so cash plans must start early.

The objection about sample size (X1, μ 0.6) is not dismissed. It is answered by a sensitivity step: double the uncertain churn and see whether the decision changes. It does not, and that answer attacks the objection with weight 0.7. The 0.30 left over is the honest residue: a sample of 24 could hide churn even worse than double.

The two conclusions answer different parts of the question, and they are independent. Someone who doubted the segment choice would still face the cash arithmetic, which is why C2 is better supported than C1.

<!-- BEGIN GENERATED: xai-startup-management -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.70, against 0.00 with no premise established; Shapley values):
  - F2 +0.38 — Small businesses: ARPA $100 a month, gross margin 80%, churn 6% a month, CAC $1,200 (last 12 months, 410 customers)
  - F3 +0.38 — Mid-market: ARPA $600 a month, gross margin 80%, churn 1.5% a month, CAC $9,000 (24 customers over 9 months)
  - X1 -0.07 — The mid-market churn rate rests on only 24 customers over nine months
- C2 (0.85, against 0.00 with no premise established; Shapley values):
  - F1 +0.42 — Cash $1.2M; net burn $100k a month (Oct 2026)
  - F3 +0.42 — Mid-market: ARPA $600 a month, gross margin 80%, churn 1.5% a month, CAC $9,000 (24 customers over 9 months)

**Why this conclusion and not the alternative (contrast).**
- C1 (0.70) rather than objection X1 (0.30) against K2: it is answered by K3.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F3 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if F3 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-startup-management -->
