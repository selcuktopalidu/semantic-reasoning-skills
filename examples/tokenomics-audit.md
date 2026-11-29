# Example: a 40 % yield that is mostly dilution

Skill: `tokenomics-audit` · Graph: [graphs/tokenomics-audit.json](graphs/tokenomics-audit.json)

## Question

NMB is a hypothetical token. At the snapshot of 1 November 2026 its max supply is 1,000M, 120M circulate and the price is $0.50. Team and investors hold 300M tokens on a 6-month cliff followed by 12 months of linear release. Staking advertises 40 % a year, 30 % paid in new NMB and 10 % from fees; 60M NMB are staked, and fees came to $3.0M over the last year. Is the design sustainable for holders over the next 18 months?

## The arithmetic

| quantity | formula | value |
|---|---|---|
| market cap | 120M × $0.50 | $60M |
| fully diluted value | 1,000M × $0.50 | $500M |
| overhang within 18 months | 300M ÷ 120M | 2.5 × float |
| monthly unlock after the cliff | 25M ÷ 120M | 21 % of float |
| emissions to stakers | 0.30 × 60M | 18M NMB, $9M a year |
| emissions ÷ revenue | $9M ÷ $3M | 3 |
| real yield | $3M ÷ (60M × $0.50) | 10 % |
| share kept by a holder who does not stake | 120 ÷ (120 + 18) | 0.87, a loss of 13 % |

## Answer

No. On both counts the holders carry the cost.

Three quarters of the 40 % staking yield is paid in newly minted tokens. That is a transfer from holders who do not stake to those who do, not income. The fee-backed real yield is 10 %, emissions are worth three times the protocol's revenue, and a holder who does not stake loses 13 % of their share a year from emissions alone (support 1.00; this is arithmetic on the stated figures).

The unlock schedule adds heavy selling pressure. Within 18 months, 300M tokens, two and a half times today's float, are released to holders who paid little, 25M a month after the cliff. Graded against a stated membership function, the overhang is fully "large". Insiders might hold their tokens, but nothing in the vesting contract or the token terms makes them (support 0.75). Order-book depth would sharpen the estimate; it is not in the data. Paying rewards from fees, tapering emissions, staggering the unlock and publishing the vesting addresses would address both problems.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-tokenomics-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is NMB's design sustainable for<br/>holders over the next 18 months?"}
    F1["<b>F1</b> Snapshot of 1 Nov 2026: max supply<br/>1,000M NMB, circulating 120M,<br/>price $0.50"]
    F2["<b>F2</b> Vesting: 300M team and investor<br/>tokens, a 6-month cliff, then<br/>linear release over 12 months (25M<br/>a month)"]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> 300M NMB, 2.5 times today's float,<br/>unlocks within 18 months; after<br/>the cliff 25M a month, 21 % of the<br/>float<br/><i>v 1.00</i>")
    D1[\"<b>D1</b> Large overhang: μ = 0 when unlocks<br/>due within 18 months are at most<br/>0.25 × float, rising linearly to 1<br/>at 1 × float"\]
    I2(("Calc · v 1.00"))
    K2("<b>K2</b> The overhang is large (μ = 1.0)<br/><i>v 1.00</i>")
    R1[["<b>R1</b> Large unlocks to holders with a<br/>low cost basis add selling<br/>pressure (a default, not a law)"]]
    I3(("FR · s 0.90 · v 0.90"))
    X1[/"<b>X1</b> Insiders may hold their tokens<br/>rather than sell<br/><i>μ 0.40</i>"\]
    E1[/"<b>E1</b> Released tokens carry no further<br/>lockup or sale restriction<br/>(vesting contract and token terms)"/]
    C2(["<b>C2</b> Unlocks will put heavy selling<br/>pressure on NMB over the next 18<br/>months<br/><i>v 0.75</i>"])
    G1("<b>G1</b> ? Order-book depth and daily<br/>volume, which decide how much of<br/>25M NMB a month the market can<br/>absorb")
    F3["<b>F3</b> Staking advertises 40 % a year: 30<br/>% paid in newly minted NMB and 10<br/>% from fees; 60M NMB, half the<br/>float, is staked"]
    F4["<b>F4</b> Fee revenue of $3.0M over the last<br/>12 months, all distributed to<br/>stakers"]
    I4(("Calc · v 1.00"))
    K3("<b>K3</b> Emissions to stakers are worth $9M<br/>a year, three times revenue; the<br/>real yield is 10 %<br/><i>v 1.00</i>")
    R2[["<b>R2</b> Yield paid in new tokens moves<br/>value from holders who do not<br/>stake to those who do; only<br/>distributed revenue is income"]]
    I5(("MP · v 1.00"))
    C1(["<b>C1</b> Three quarters of NMB's 40 %<br/>staking yield is dilution, not<br/>income: the real yield is 10 %,<br/>and holders who do not stake lose …<br/><i>v 1.00</i>"])
    T1[\"<b>T1</b> Pay staking rewards from fees and<br/>taper emissions; stagger the<br/>unlock and publish the vesting<br/>addresses"/]
    F1 --> I1
    F2 --> I1
    I1 ==> K1
    K1 --> I2
    D1 --> I2
    I2 ==> K2
    K2 --> I3
    R1 --> I3
    I3 ==> C2
    X1 -.->|attacks| C2
    E1 -.->|attacks 0.75| X1
    G1 -->|would sharpen| C2
    F1 --> I4
    F3 --> I4
    F4 --> I4
    I4 ==> K3
    K3 --> I5
    R2 --> I5
    I5 ==> C1
    T1 -->|remedies| C1
    T1 -->|remedies| C2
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
    class F1,F2,F3,F4 fact
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3 claim
    class D1 definition
    class R1,R2 rule
    class X1 objection
    class E1 evidence
    class C2,C1 conclusion
    class G1 gap
    class T1 action
    linkStyle 9,10 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-tokenomics-audit -->

<!-- BEGIN GENERATED: check-tokenomics-audit -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C2: Unlocks will put heavy selling pressure on NMB over the next 18 months | 0.75 | IN |
| C1: Three quarters of NMB's 40 % staking yield is dilution, not income: the real yield is 10 %, and holders who do not stake lose 13 % of their share a year from emissions alone | 1.00 | IN |
<!-- END GENERATED: check-tokenomics-audit -->

## How and why

The yield conclusion is an identity applied to arithmetic, which is why it is certain once the figures are. The three stated facts carry equal shares, and the counterfactual names each one.

The selling-pressure conclusion runs through a vague predicate. "Large overhang" is defined before it is used (D1: μ = 0 at a quarter of the float, 1 at the whole float), and grading u = 2.5 is then arithmetic. The vagueness sits in the definition, where a reader can see it and disagree with it. The graded rule that turns a large overhang into selling pressure is not a law, so it fires with strength 0.9.

The objection that insiders may hold (X1, μ 0.4) is answered only in part. The absence of any remaining lockup (E1) shows that nothing stops them from selling, not that they will sell, so the answer attacks with weight 0.75. What survives of the objection, 0.25, is exactly what the conclusion's 0.75 leaves open.

<!-- BEGIN GENERATED: xai-tokenomics-audit -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C2 (0.75, against 0.00 with no premise established; Shapley values):
  - F1 +0.39 — Snapshot of 1 Nov 2026: max supply 1,000M NMB, circulating 120M, price $0.50
  - F2 +0.39 — Vesting: 300M team and investor tokens, a 6-month cliff, then linear release over 12 months (25M a month)
  - X1 -0.06 — Insiders may hold their tokens rather than sell
  - E1 +0.04 — Released tokens carry no further lockup or sale restriction (vesting contract and token terms)
- C1 (1.00, against 0.00 with no premise established; Shapley values):
  - F1 +0.33 — Snapshot of 1 Nov 2026: max supply 1,000M NMB, circulating 120M, price $0.50
  - F3 +0.33 — Staking advertises 40 % a year: 30 % paid in newly minted NMB and 10 % from fees; 60M NMB, half the float, is staked
  - F4 +0.33 — Fee revenue of $3.0M over the last 12 months, all distributed to stakers

**Why this conclusion and not the alternative (contrast).**
- C2 (0.75) rather than objection X1 (0.25) against C2: it is answered by E1.

**Smallest change that would flip it (counterfactual).**
- C2 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F3 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F4 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-tokenomics-audit -->
