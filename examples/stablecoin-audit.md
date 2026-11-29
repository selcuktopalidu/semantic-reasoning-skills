# Example: a stablecoin that is 101 % backed and still short

Skill: `stablecoin-audit` · Model: [models/stablecoin-mint.json](models/stablecoin-mint.json) · Graph: [graphs/stablecoin-audit.json](graphs/stablecoin-audit.json)

## Question

USDX is a hypothetical dollar stablecoin. Its attestation as of 30 September 2026 shows reserves of $1,010M (cash and demand deposits $200M, Treasury bills due within 93 days $700M, commercial paper $110M) against 1,000M USDX outstanding. Its white paper says that every USDX is matched by reserves or by a deposit in transit. The minting contract has a "fast mint" for partners:

```solidity
// USDXMinter.sol (excerpt)
function fastMint(uint256 id) external onlyPartner {
    require(tickets[id].status == Status.Open, "no ticket");                 // line 57
    tickets[id].status = Status.FastMinted;
    usdx.mint(tickets[id].partner, tickets[id].amount);
}
```

Is USDX fully backed, and can its issuance break the backing?

## The issuance model

The mint and redeem rules as a state machine for `model_audit.py`, counted in units of one deposit; `backing` tracks reserves plus deposits in transit.

<!-- BEGIN GENERATED: model-stablecoin-mint -->
```mermaid
stateDiagram-v2
    [*] --> operating
    operating --> operating : deposit_initiated [in_transit == 0 and backing < 2] / in_transit += 1, backing += 1
    operating --> operating : deposit_settled [in_transit >= 1] / in_transit -= 1, reserves += 1
    operating --> operating : deposit_reversed [in_transit >= 1] / in_transit -= 1, backing -= 1
    operating --> operating : mint [supply < reserves] / supply += 1
    operating --> operating : fast_mint [in_transit >= 1 and supply < backing] / supply += 1
    operating --> operating : redeem [supply >= 1 and reserves >= 1] / supply -= 1, reserves -= 1, backing -= 1
```
<!-- END GENERATED: model-stablecoin-mint -->

<!-- BEGIN GENERATED: audit-stablecoin-mint -->
#### Model audit: USDX mint and redeem

Explored 13 configurations over 1 of 1 declared states.
Observed variable ranges: backing ∈ [0, 2], in_transit ∈ [0, 1], reserves ∈ [0, 2], supply ∈ [0, 2].

2 finding(s): 2 major.

##### 1. [major] Invariant broken: supply never exceeds settled reserves (issue only on receipt of funds)

Invariant inv1 (supply <= reserves) fails in state operating with backing=1, in_transit=1, reserves=0, supply=1.

Shortest trace: `operating —deposit_initiated→ operating —fast_mint→ operating`

Property: Declared invariants must hold in every reachable situation. Fix: Guard the transition that breaks the invariant or correct its effect.

##### 2. [major] Invariant broken: supply never exceeds reserves plus deposits in transit (the issuer's own claim)

Invariant inv2 (supply <= backing) fails in state operating with backing=0, in_transit=0, reserves=0, supply=1.

Shortest trace: `operating —deposit_initiated→ operating —fast_mint→ operating —deposit_reversed→ operating`

Property: Declared invariants must hold in every reachable situation. Fix: Guard the transition that breaks the invariant or correct its effect.
<!-- END GENERATED: audit-stablecoin-mint -->

## Answer

Not on the standard that matters. Total reserves cover 101 % of supply, but only $900M of them are assets that count under the GENIUS Act's one-to-one rule. Commercial paper is not on the statutory list, so eligible coverage is 90 %, a $100M shortfall (support 0.90, on the assumption that USDX is offered as a US payment stablecoin; the rule applies from 18 January 2027 at the latest). Before then, at least $100M should move from commercial paper into eligible assets, and each attestation should report eligible coverage as well as the total.

The issuance has a defect of its own. `fastMint` accepts a deposit ticket that is merely open, not settled. The model checker finds two shortest counterexamples. After two steps (a deposit starts, a fast mint follows), tokens circulate with no settled reserve behind them. A third step, the reversal of the deposit, leaves them unbacked for good and breaks even the white paper's weaker promise. A test on a local chain replays that trace. The remedy is to mint only on settled deposits, or to cap and collateralise fast mint per partner, and to keep both invariants as tests (support 0.90).

The attestation covers one date. It says nothing about the composition between attestations or about the issuer's other liabilities.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-stablecoin-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is USDX fully backed, and can its<br/>issuance break the backing?"}
    A1>"<b>A1</b> USDX is offered as a US payment<br/>stablecoin, so the GENIUS Act<br/>reserve rule is the standard"]
    F1["<b>F1</b> Attestation at 30 Sep 2026:<br/>reserves $1,010M = cash and demand<br/>deposits $200M + Treasury bills<br/>due within 93 days $700M + …"]
    F2["<b>F2</b> 1,000M USDX outstanding on that<br/>date, all chains counted once"]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> Total reserves cover 101 % of<br/>supply<br/><i>v 1.00</i>")
    R1[["<b>R1</b> GENIUS Act: reserves at least 1:1<br/>in listed assets only (US<br/>currency, insured demand deposits,<br/>Treasuries with at most 93 days to …"]]
    I2(("Calc · v 1.00"))
    C1(["<b>C1</b> USDX is not fully backed by<br/>eligible, cash-like reserves: 90 %<br/>eligible coverage, a $100M<br/>shortfall, although total coverage …<br/><i>v 0.90</i>"])
    X1[/"<b>X1</b> The commercial paper is<br/>short-dated and highly rated, so<br/>it is as good as cash and the<br/>backing is effectively 101 %<br/><i>v 0.10</i>"\]
    E1[/"<b>E1</b> In March 2020 the commercial-paper<br/>market seized up and the Federal<br/>Reserve set up a funding facility<br/>for it; in stress it is not as …<br/><i>p 0.90</i>"/]
    G1("<b>G1</b> ? Reserve composition between<br/>attestation dates, and the<br/>issuer's other liabilities")
    T1[\"<b>T1</b> Move at least $100M from<br/>commercial paper into eligible<br/>assets before the rule applies,<br/>and report eligible coverage in …"/]
    E2[/"<b>E2</b> USDXMinter.sol:57 fastMint accepts<br/>an open deposit ticket; it does<br/>not require the deposit to have<br/>settled"/]
    A2>"<b>A2</b> The model stablecoin-mint.json<br/>encodes USDXMinter's mint,<br/>settlement, reversal and<br/>redemption rules<br/><i>v 1.00</i>"]
    R2[["<b>R2</b> Tokens are created only against<br/>funds received: supply never<br/>exceeds settled reserves (MiCA<br/>Art. 49(3) says the same of …"]]
    E3[/"<b>E3</b> model_audit.py, trace<br/>deposit_initiated → fast_mint:<br/>supply 1 with settled reserves 0<br/>(invariant inv1 broken)"/]
    E4[/"<b>E4</b> model_audit.py, trace<br/>deposit_initiated → fast_mint →<br/>deposit_reversed: supply 1 with<br/>reserves plus deposits in transit …"/]
    I3(("MC · v 1.00"))
    E5[/"<b>E5</b> Foundry test replaying the second<br/>trace on a local chain: after the<br/>reversal totalSupply exceeds the<br/>reserve balance"/]
    C2(["<b>C2</b> Fast mint issues USDX before the<br/>funds arrive, and a reversed<br/>deposit leaves those tokens<br/>permanently unbacked (confirmed by …<br/><i>v 0.90</i>"])
    X2[/"<b>X2</b> Only vetted partners can<br/>fast-mint, and they are bound by<br/>contract to make good on reversed<br/>deposits<br/><i>μ 0.50</i>"\]
    E6[/"<b>E6</b> Neither the contract nor the<br/>operations manual caps a partner's<br/>fast-mint exposure or asks for<br/>collateral; the promise is a …<br/><i>p 0.90</i>"/]
    T2[\"<b>T2</b> Mint only on settled deposits, or<br/>cap fast mint per partner and<br/>collateralise it; keep both<br/>invariants as tests"/]
    F1 --> I1
    F2 --> I1
    I1 ==> K1
    F1 --> I2
    F2 --> I2
    R1 --> I2
    A1 --> I2
    I2 ==> C1
    K1 -->|supports 0.40| X1
    X1 -.->|attacks| C1
    E1 -.->|attacks| X1
    G1 -->|would show if the shortfall persists| C1
    T1 -->|fixes| C1
    E2 -->|supports| A2
    A2 --> I3
    R2 --> I3
    E3 --> I3
    E4 --> I3
    I3 ==> C2
    E5 -->|supports| C2
    X2 -.->|attacks| C2
    E6 -.->|attacks| X2
    T2 -->|fixes| C2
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
    class A1,A2 assumption
    class F1,F2 fact
    class I1,I2,I3 inference
    class K1 claim
    class R1,R2 rule
    class C1,C2 conclusion
    class X1,X2 objection
    class E1,E2,E3,E4,E5,E6 evidence
    class G1 gap
    class T1,T2 action
    linkStyle 9,10,20,21 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-stablecoin-audit -->

<!-- BEGIN GENERATED: check-stablecoin-audit -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: USDX is not fully backed by eligible, cash-like reserves: 90 % eligible coverage, a $100M shortfall, although total coverage is 101 % | 0.90 | IN |
| C2: Fast mint issues USDX before the funds arrive, and a reversed deposit leaves those tokens permanently unbacked (confirmed by test) | 0.90 | IN |
<!-- END GENERATED: check-stablecoin-audit -->

## How and why

The reserve conclusion needs two computations. Total coverage (K1) answers the question the issuer chose to report. Eligible coverage answers the question the rule asks, and it rests on one extra premise, the choice of rule (A1). That is why the counterfactual names A1 beside the two attested figures: with a different frame, the same arithmetic gives a different verdict.

The objection that commercial paper is as good as cash (X1) draws some plausibility from the 101 % total, so K1 supports it, with weight 0.4. What happened in March 2020 answers it (E1): the commercial-paper market stopped working and needed a Federal Reserve facility. That answer is strong but not certain (p 0.9), which keeps the conclusion at 0.90.

The issuance conclusion rests on the model check. It is deductive for the model, because the search covered all 13 reachable configurations, and it holds for the code as far as the model is faithful (A2). Line 57 is the evidence for that fidelity, and the local test (E5) closes the gap between model and code, which is why the test carries most of the weight. The partner defence (X2) fails because nothing caps or collateralises a partner's exposure (E6). A promise to make good is a credit exposure, not a control.

The two invariants differ on purpose. `inv1` is the regulatory one: issue only on receipt of funds, which MiCA states in so many words for e-money tokens. `inv2` is the issuer's own, weaker promise. The checker breaks `inv1` in two steps and `inv2` in three, so the white paper's promise fails one step after the rule does.

<!-- BEGIN GENERATED: xai-stablecoin-audit -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.90, against 0.00 with no premise established; Shapley values):
  - A1 +0.28 — USDX is offered as a US payment stablecoin, so the GENIUS Act reserve rule is the standard
  - F1 +0.28 — Attestation at 30 Sep 2026: reserves $1,010M = cash and demand deposits $200M + Treasury bills due within 93 days $700M + commercial paper $110M
  - F2 +0.28 — 1,000M USDX outstanding on that date, all chains counted once
  - E1 +0.08 — In March 2020 the commercial-paper market seized up and the Federal Reserve set up a funding facility for it; in stress it is not as good as cash
- C2 (0.90, against 0.00 with no premise established; Shapley values):
  - E5 +0.67 — Foundry test replaying the second trace on a local chain: after the reversal totalSupply exceeds the reserve balance
  - E6 +0.15 — Neither the contract nor the operations manual caps a partner's fast-mint exposure or asks for collateral; the promise is a credit exposure, not a control
  - X2 -0.13 — Only vetted partners can fast-mint, and they are bound by contract to make good on reversed deposits
  - E2 +0.07 — USDXMinter.sol:57 fastMint accepts an open deposit ticket; it does not require the deposit to have settled
  - E3 +0.07 — model_audit.py, trace deposit_initiated → fast_mint: supply 1 with settled reserves 0 (invariant inv1 broken)
  - E4 +0.07 — model_audit.py, trace deposit_initiated → fast_mint → deposit_reversed: supply 1 with reserves plus deposits in transit 0 (the issuer's own claim, inv2, broken)

**Why this conclusion and not the alternative (contrast).**
- C1 (0.90) rather than objection X1 (0.10) against C1: it is answered by E1.
- C2 (0.90) rather than objection X2 (0.10) against C2: it is answered by E6.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if A1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- No single premise, changed on its own, would overturn C2: it rests on independent lines of support or on background rules only.
<!-- END GENERATED: xai-stablecoin-audit -->
