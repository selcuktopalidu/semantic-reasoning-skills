# Example: a "mudaraba" vault that pays a fixed 8 %

Skill: `islamic-smart-contract-audit` · Graph: [graphs/islamic-smart-contract-audit.json](graphs/islamic-smart-contract-audit.json)

## Question

HYV, the Halal Yield Vault, is a hypothetical ERC-4626 vault. Its white paper calls it a mudaraba and describes 8 % a year as the expected profit. Is it compliant with the AAOIFI Shari'ah Standards?

```solidity
// Vault.sol (excerpts)
uint256 public constant APY_BPS = 800; // "mudaraba profit"                          // line 23
function accrued(address u) public view returns (uint256) {
    return deposits[u].amount * APY_BPS * (block.timestamp - deposits[u].since) / (365 days * 10_000);
}                                                                                     // line 31
function withdraw() external {
    uint256 owed = deposits[msg.sender].amount + accrued(msg.sender);                // line 95
    if (totalAssets() < owed) reserve.cover(owed - totalAssets());                   // line 96
    // ... pays owed to the depositor                                                 // line 97
}

// Strategy.sol
lendingPool.supply(address(usdc), amount, address(this), 0);                        // line 51

// ProxyAdmin: owned by one externally owned account; upgradeTo and setStrategy take effect at once
```

## Answer

No, as the code stands. This is an audit against AAOIFI's published standards, not a fatwa; the product's Sharia board must rule.

HYV is a mudaraba in name only. It pays a return fixed at 8 % of capital, accrued by time and paid whatever the vault earns, and it guarantees principal and return out of the operator's reserve. Standard No. 13 excludes both features, so in substance this is a loan with a stipulated increase. The vault also earns its income by lending the deposits at interest. Riba thus enters twice, in the payout and in the income, and either alone settles the matter (support 1.00). The white paper's label does not change this: in contracts, effect is given to meanings, not to words (Majalla, art. 3).

The terms are not fixed either. One key can change the rate and the strategy at once, and the Sharia board has no role in the code. Depositors' advance consent to whatever the operator decides does not make an unknown term known (support 0.80). Whether the board reviewed the deployed bytecode or only the white paper cannot be seen from the code.

Three remedies would make the design compliant. The first is a profit-sharing ratio applied to realised net profit, with losses borne by capital except for misconduct. The second is investment only in screened assets, with any impermissible income routed to charity in code. The third puts a timelock and a multisig that includes the board in front of every upgrade and parameter change, publishes the hash of each resolution, and lets depositors exit before new terms apply.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-islamic-smart-contract-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is the Halal Yield Vault a valid<br/>mudaraba under the AAOIFI<br/>standards?"}
    E1[/"<b>E1</b> Vault.sol:23-31 pays every<br/>depositor 8 % a year on the amount<br/>deposited, accrued per second,<br/>whatever the vault earns"/]
    E2[/"<b>E2</b> Vault.sol:95-97 withdraw repays<br/>principal plus accrued() even<br/>after a loss, covering any<br/>shortfall from the operator's …"/]
    R1[["<b>R1</b> AAOIFI SS 13 (mudaraba): profit is<br/>a ratio of actual profit agreed at<br/>contracting; losses fall on the<br/>capital unless the manager is …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> In substance HYV is a loan with a<br/>stipulated 8 % increase, not a<br/>mudaraba<br/><i>v 1.00</i>")
    X1[/"<b>X1</b> The white paper calls HYV a<br/>mudaraba and the 8 % an expected<br/>profit, not a promise<br/><i>μ 0.50</i>"\]
    R2[["<b>R2</b> Majalla, art. 3: in contracts,<br/>effect is given to intentions and<br/>meanings, not to words and forms"]]
    R3[["<b>R3</b> Riba: a stipulated increase on a<br/>loan, or income from lending at<br/>interest, is prohibited (Qur'an<br/>2:275)"]]
    I2(("MP · v 1.00"))
    E3[/"<b>E3</b> Strategy.sol:51 supplies the<br/>deposits to an interest-bearing<br/>lending pool"/]
    I3(("MP · v 1.00"))
    C1(["<b>C1</b> As coded, HYV is an<br/>interest-bearing deposit, not a<br/>mudaraba: it guarantees 8 % on<br/>capital and earns it by lending at …<br/><i>v 1.00</i>"])
    E4[/"<b>E4</b> ProxyAdmin is owned by one<br/>externally owned account;<br/>upgradeTo and setStrategy take<br/>effect at once; the Sharia board …"/]
    R4[["<b>R4</b> The terms of a contract, above all<br/>the profit ratio or price, must be<br/>known and agreed at contracting; a<br/>term one party can change at will …"]]
    I4(("MP · v 1.00"))
    X2[/"<b>X2</b> Depositors accepted terms of use<br/>that let the operator change<br/>parameters<br/><i>μ 0.50</i>"\]
    R5[["<b>R5</b> Consent in advance to a rate that<br/>one party will set later leaves<br/>the counter-value unknown at<br/>contracting"]]
    C2(["<b>C2</b> The operator can change HYV's rate<br/>and strategy alone and at once, so<br/>its terms are not fixed at<br/>contracting and no Sharia approval …<br/><i>v 0.80</i>"])
    G1("<b>G1</b> ? Whether the Sharia board<br/>reviewed the deployed bytecode or<br/>only the white paper")
    T1[\"<b>T1</b> Replace the fixed rate with a<br/>profit-sharing ratio applied to<br/>realised net profit, with losses<br/>borne by capital except for …"/]
    T2[\"<b>T2</b> Invest only in screened assets<br/>(sukuk, murabaha or ijara<br/>receivables) and route any<br/>impermissible income to charity in …"/]
    T3[\"<b>T3</b> Put upgrades and parameter changes<br/>behind a timelock and a multisig<br/>that includes the Sharia board,<br/>publish the hash of each …"/]
    E1 --> I1
    E2 --> I1
    R1 --> I1
    I1 ==> K1
    X1 -.->|attacks| K1
    R2 -.->|attacks| X1
    K1 --> I2
    R3 --> I2
    I2 ==> C1
    E3 --> I3
    R3 --> I3
    I3 ==> C1
    E4 --> I4
    R4 --> I4
    I4 ==> C2
    X2 -.->|attacks| C2
    R5 -.->|attacks 0.80| X2
    G1 -->|would show whether| C2
    T1 -->|remedies| C1
    T2 -->|remedies| C1
    T3 -->|remedies| C2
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
    class E1,E2,E3,E4 evidence
    class R1,R2,R3,R4,R5 rule
    class I1,I2,I3,I4 inference
    class K1 claim
    class X1,X2 objection
    class C1,C2 conclusion
    class G1 gap
    class T1,T2,T3 action
    linkStyle 4,5,15,16 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-islamic-smart-contract-audit -->

<!-- BEGIN GENERATED: check-islamic-smart-contract-audit -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: As coded, HYV is an interest-bearing deposit, not a mudaraba: it guarantees 8 % on capital and earns it by lending at interest, contrary to AAOIFI SS 13 | 1.00 | IN |
| C2: The operator can change HYV's rate and strategy alone and at once, so its terms are not fixed at contracting and no Sharia approval binds the deployed code | 0.80 | IN |
<!-- END GENERATED: check-islamic-smart-contract-audit -->

## How and why

The audit turns on one classification step (I1). It compares the behaviour of lines 23–31 and 95–97 with the conditions of Standard No. 13, and two of them fail. The step cites the code, not the label. The label comes in as the strongest objection (X1) and is answered by the Majalla maxim (R2), which makes the behaviour decisive. Because R2 is a background rule, held fixed in the attribution, defeating the objection costs the conclusion nothing.

The riba conclusion has two independent lines, the guaranteed increase (through K1) and the interest income (E3). That is why no single premise, changed on its own, would overturn it: fixing the payout alone would still leave a vault that lends at interest. The attribution shows the asymmetry. E3 carries most of the support on its own, while E1 and E2, which are needed together, share the rest.

The governance conclusion follows from E4 and the rule that terms must be known at contracting (R4). Advance consent (X2) is the serious objection. The gharar analysis (R5) answers it with weight 0.8, not 1, because some jurists accept a price fixed later by an outside reference such as the market price, though not one left to a party's discretion. That keeps the conclusion at 0.80.

<!-- BEGIN GENERATED: xai-islamic-smart-contract-audit -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (1.00, against 0.00 with no premise established; Shapley values):
  - E3 +0.67 — Strategy.sol:51 supplies the deposits to an interest-bearing lending pool
  - E1 +0.17 — Vault.sol:23-31 pays every depositor 8 % a year on the amount deposited, accrued per second, whatever the vault earns
  - E2 +0.17 — Vault.sol:95-97 withdraw repays principal plus accrued() even after a loss, covering any shortfall from the operator's reserve
- C2 (0.80, against 0.00 with no premise established; Shapley values):
  - E4 +0.90 — ProxyAdmin is owned by one externally owned account; upgradeTo and setStrategy take effect at once; the Sharia board holds no role
  - X2 -0.10 — Depositors accepted terms of use that let the operator change parameters

**Why this conclusion and not the alternative (contrast).**
- C1 (1.00) rather than objection X1 (0.00) against K1: it is answered by R2.
- C2 (0.80) rather than objection X2 (0.20) against C2: it is answered by R5.

**Smallest change that would flip it (counterfactual).**
- No single premise, changed on its own, would overturn C1: it rests on independent lines of support or on background rules only.
- C2 would no longer be accepted if E4 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-islamic-smart-contract-audit -->
