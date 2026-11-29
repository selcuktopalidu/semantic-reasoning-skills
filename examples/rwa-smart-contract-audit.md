# Example: a holder restriction that `transferFrom` bypasses

Skill: `rwa-smart-contract-audit` · Graph: [graphs/rwa-smart-contract-audit.json](graphs/rwa-smart-contract-audit.json)

## Question

HTF is a hypothetical tokenized Treasury-bill fund. Its units may be held only by investors whom the transfer agent has verified. Does the token enforce that, and are redemptions priced safely?

```solidity
// HTFToken.sol (excerpt; inherits OpenZeppelin ERC20)
function transfer(address to, uint256 amount) public override returns (bool) {
    require(registry.isVerified(to), "receiver not verified");              // line 41
    return super.transfer(to, amount);
}
// transferFrom is not overridden

function redeem(uint256 shares) external {
    (, int256 nav, , uint256 updatedAt, ) = navOracle.latestRoundData();     // line 88
    uint256 usdc = shares * uint256(nav) / 1e20;                             // line 89
    _burn(msg.sender, shares);
    usdcToken.safeTransfer(msg.sender, usdc);
}
```

## Answer

No on the first point, and only conditionally on the second.

The eligible-holder rule is checked in `transfer` but not in `transferFrom`, which HTF inherits unchanged from ERC-20. A verified holder can therefore approve anyone, and that party can move the units to an address that was never verified. A test on a local chain confirms it: 100 HTF end up with an unverified address. Severity is high. The fix is to put the registry check in `_update`, the internal function through which every transfer, mint and burn passes in OpenZeppelin 5, and to keep the test as a regression test. What an unverified holder then owns in law depends on whether the transfer agent's register or the chain is the record of ownership, and only the fund's documents can settle that.

`redeem` prices units with the oracle's answer as it comes. It does not check that the answer is fresh or that it is positive. For a Treasury-bill fund the routine cost of a stale price is small, but an invalid answer is not: with `nav = 0` the function burns the shares and pays nothing. Severity is medium (support 0.80). Checking `updatedAt` against the feed's heartbeat, requiring `nav > 0` and pausing redemptions while the feed is stale removes it. The final grade depends on how often the feed updates and how far the NAV can move between two updates.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-rwa-smart-contract-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Does HTF enforce its<br/>eligible-holder rule and price<br/>redemptions safely?"}
    N1["<b>N1</b> HTFToken: ERC-20 fund units with<br/>an identity registry"]
    N2["<b>N2</b> Transfer agent's register of unit<br/>holders"]
    E1[/"<b>E1</b> HTFToken.sol:41 transfer requires<br/>a verified receiver"/]
    E2[/"<b>E2</b> HTFToken.sol does not override<br/>transferFrom; the inherited<br/>ERC20.transferFrom moves balances<br/>without consulting the registry"/]
    R1[["<b>R1</b> A permissioned token's holder<br/>restriction must hold on every<br/>path that changes balances<br/>(ERC-3643 requires a verified …"]]
    I1(("Cases · v 1.00"))
    E3[/"<b>E3</b> Foundry test: verified holder A<br/>approves B; B calls<br/>transferFrom(A, U, 100e18) for an<br/>unverified U; the call succeeds …"/]
    X1[/"<b>X1</b> The fund's web app only lets<br/>verified investors start a<br/>transfer<br/><i>μ 0.30</i>"\]
    E4[/"<b>E4</b> transferFrom is an external<br/>function of a public contract and<br/>can be called directly, without<br/>the app"/]
    C1(["<b>C1</b> HTF's eligible-holder rule can be<br/>bypassed through approve and<br/>transferFrom (high severity;<br/>confirmed by test)<br/><i>v 1.00</i>"])
    G1("<b>G1</b> ? Whether the transfer agent's<br/>register or the chain is the legal<br/>record of ownership; this decides<br/>what an unverified holder actually …")
    T1[\"<b>T1</b> Enforce the registry check in<br/>_update (OpenZeppelin 5), which<br/>every transfer, mint and burn<br/>passes through, and keep E3 as a …"/]
    E5[/"<b>E5</b> HTFToken.sol:88-89 redeem reads<br/>the NAV feed and uses the answer<br/>without checking updatedAt or that<br/>it is positive"/]
    R2[["<b>R2</b> An oracle answer must be checked<br/>for freshness and validity before<br/>it prices a payout (OWASP<br/>SC03:2026 Price Oracle …"]]
    I2(("MP · v 1.00"))
    C2(["<b>C2</b> Redemptions can be priced at a<br/>stale or invalid NAV (medium<br/>severity)<br/><i>v 0.80</i>"])
    X2[/"<b>X2</b> A Treasury-bill fund's NAV barely<br/>moves between daily updates, so a<br/>stale price costs holders little<br/><i>μ 0.50</i>"\]
    E6[/"<b>E6</b> An invalid answer is not a small<br/>move: with nav = 0, line 89 pays<br/>nothing while redeem still burns<br/>the shares"/]
    G2("<b>G2</b> ? The NAV feed's update interval<br/>and alarms, and the largest NAV<br/>move between two updates")
    T2[\"<b>T2</b> Require updatedAt within the<br/>feed's heartbeat and nav #gt; 0,<br/>and pause redemptions while the<br/>feed is stale"/]
    N1 -->|mirrors| N2
    E1 --> I1
    E2 --> I1
    R1 --> I1
    I1 ==> C1
    E3 -->|supports| C1
    X1 -.->|attacks| C1
    E4 -.->|attacks| X1
    G1 -->|consequence depends on| C1
    T1 -->|fixes| C1
    E5 --> I2
    R2 --> I2
    I2 ==> C2
    X2 -.->|attacks| C2
    E6 -.->|attacks 0.80| X2
    G2 -->|severity depends on| C2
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
    class N1,N2 entity
    class E1,E2,E3,E4,E5,E6 evidence
    class R1,R2 rule
    class I1,I2 inference
    class X1,X2 objection
    class C1,C2 conclusion
    class G1,G2 gap
    class T1,T2 action
    linkStyle 6,7,13,14 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-rwa-smart-contract-audit -->

<!-- BEGIN GENERATED: check-rwa-smart-contract-audit -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: HTF's eligible-holder rule can be bypassed through approve and transferFrom (high severity; confirmed by test) | 1.00 | IN |
| C2: Redemptions can be priced at a stale or invalid NAV (medium severity) | 0.80 | IN |
<!-- END GENERATED: check-rwa-smart-contract-audit -->

## How and why

The first finding comes from a case analysis, not from a pattern. A holder restriction is a universal claim: on every path that changes balances, the receiver is eligible. There are finitely many such paths, so the claim can be checked function by function, and one unchecked path (E2) refutes it. That is why the step is deductive. The test (E3) makes the finding independent of the reading and carries the largest share of the conclusion; the two facts read from the code carry most of the rest.

The strongest defence of the code is that the fund's web app lets only verified investors start a transfer (X1). It fails because a public contract can be called without the app (E4). A restriction enforced off chain is not a control on chain, which is the first point of the execution model in `smart-contract-security.md`.

The second finding is a plain application of the oracle rule, and its weight sits on the quoted code. The objection that Treasury-bill NAVs hardly move is fair for ordinary staleness, so the answer to it, which is about invalid answers, attacks it with weight 0.8 rather than 1. The finding is left at 0.80 instead of 1, which is the graph's way of saying "medium, pending G2".

Neither finding reaches the off-chain half of the fund. The two gaps record what the chain cannot show: which register is the legal record, and how the NAV feed behaves.

<!-- BEGIN GENERATED: xai-rwa-smart-contract-audit -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (1.00, against 0.00 with no premise established; Shapley values):
  - E3 +0.63 — Foundry test: verified holder A approves B; B calls transferFrom(A, U, 100e18) for an unverified U; the call succeeds and U holds 100 HTF
  - E1 +0.16 — HTFToken.sol:41 transfer requires a verified receiver
  - E2 +0.16 — HTFToken.sol does not override transferFrom; the inherited ERC20.transferFrom moves balances without consulting the registry
  - E4 +0.11 — transferFrom is an external function of a public contract and can be called directly, without the app
  - X1 -0.06 — The fund's web app only lets verified investors start a transfer
- C2 (0.80, against 0.00 with no premise established; Shapley values):
  - E5 +0.85 — HTFToken.sol:88-89 redeem reads the NAV feed and uses the answer without checking updatedAt or that it is positive
  - X2 -0.15 — A Treasury-bill fund's NAV barely moves between daily updates, so a stale price costs holders little
  - E6 +0.10 — An invalid answer is not a small move: with nav = 0, line 89 pays nothing while redeem still burns the shares

**Why this conclusion and not the alternative (contrast).**
- C1 (1.00) rather than objection X1 (0.00) against C1: it is answered by E4.
- C2 (0.80) rather than objection X2 (0.20) against C2: it is answered by E6.

**Smallest change that would flip it (counterfactual).**
- No single premise, changed on its own, would overturn C1: it rests on independent lines of support or on background rules only.
- C2 would no longer be accepted if E5 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-rwa-smart-contract-audit -->
