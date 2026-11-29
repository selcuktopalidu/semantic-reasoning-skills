# Auditing stablecoins

## Contents
1. What kind of stablecoin
2. "Fully backed" is two claims
3. Reserve analysis
4. Issuance and redemption controls in code
5. The peg, redemption and runs
6. Crypto-collateralised designs
7. Algorithmic and synthetic designs
8. Regulatory frames (verify the current text)
9. Attestations, audits and what they do not cover
10. Graph pattern and checklist

## 1. What kind of stablecoin

- **Fiat-backed.** A claim on an issuer that holds cash and short-dated government debt.
- **Commodity-backed.** A claim on an issuer that holds a commodity, usually gold; check whether the metal is allocated and identified.
- **Crypto-collateralised.** Debt positions over-collateralised by other crypto-assets, with liquidations when the collateral falls.
- **Algorithmic.** Supply managed by a mechanism, often with a sister token, without full external backing. Terra's UST lost its peg and collapsed in May 2022.
- **Synthetic or hedged.** A crypto position hedged with derivatives, exposed to funding rates, exchanges and custodians.

The risk questions differ by type; settle the type before anything else.

## 2. "Fully backed" is two claims

1. **Assets.** The reserves are sufficient, eligible under the applicable rule, liquid when redemptions come, unencumbered, and held for the holders rather than for the issuer's other creditors.
2. **Issuance.** Tokens are created only against funds actually received and destroyed when redeemed, on every chain where the token exists, by every party that can mint.

Reports and attestations speak to the first claim at a date. The second is a property of code and operations and needs evidence of its own: the contracts, the minting procedure and a check of the invariants over the whole flow.

## 3. Reserve analysis

Compute, in code and from dated sources:

- **coverage** = reserves ÷ tokens outstanding, in total and by asset class;
- **eligible coverage** = eligible reserves ÷ tokens outstanding, where eligibility is the applicable rule's list (§8), not the issuer's description;
- a **liquidity ladder**: what can be turned into cash on day 0, day 1 and day 7, against plausible redemptions on a bad day;
- **concentration** by bank and custodian, **maturities** and interest-rate risk (a bond sold before maturity can realise a loss), **encumbrance** (pledged, lent or reused assets), **segregation** and bankruptcy remoteness;
- **supply across chains**: native tokens on each chain plus bridged representations, each counted once (a bridged token is a claim on native tokens locked elsewhere).

A coverage above 100 % says nothing about eligibility or liquidity; report each separately.

## 4. Issuance and redemption controls in code

Mint authority (who can mint, per-minter allowances, caps, multisig and delay), burn on redemption, pause, freeze and blocklist (and the legal basis for using them), upgradeability, rescue functions, and cross-chain issuance (burn-and-mint messaging versus lock-and-mint bridges, and who controls the messages). The central invariant is that supply never exceeds settled reserves. Model the flow — deposit initiated, deposit settled, mint, deposit reversed, redemption, cross-chain transfer — as a state machine for `scripts/model_audit.py`, with the invariant declared, and turn every counterexample trace into a test against the contract. Fast-minting against deposits that have not settled, and minting on one chain before the burn on another is final, are typical places where the invariant breaks.

## 5. The peg, redemption and runs

There are two markets. In the primary market, verified clients mint and redeem with the issuer at par, subject to minimums, fees and timing. In the secondary market, everyone else trades on exchanges. Arbitrage between them holds the price near par only while redemption is credible and accessible; when holders doubt it, they run, as depositors do in the model of Diamond and Dybvig (1983). Gorton and Zhang (2023) compare stablecoins with the private bank notes of the free-banking era. In March 2023 USDC traded well below one dollar after its issuer disclosed that about $3.3 billion of its reserves were held at Silicon Valley Bank, which had just failed; Liu, Makarov and Schoar (2023) trace the run on TerraUSD. Check who can redeem, the minimum, the fee, the speed and any gates; whether the liquidity ladder covers a plausible run; and the coin's peg history.

## 6. Crypto-collateralised designs

Collateral ratio and liquidation threshold; the oracles and their failure modes; the liquidation mechanism (auctions, keepers) and how it behaves when prices gap faster than liquidations can run; bad debt and the backstop that absorbs it (surplus buffer, dilution of a governance token); collateral concentration, including collateral that is itself a fiat-backed stablecoin, which brings that issuer's risks with it. Klages-Mundt et al. (2020) set out the economics.

## 7. Algorithmic and synthetic designs

A mechanism that defends the peg by issuing a sister token works only while that token keeps its value. When the peg slips, the mechanism issues more of the sister token, its price falls, and the defence weakens just when it is needed; this reflexive loop is the "death spiral". For hedged designs, list every dependency: funding rates (which can turn negative), the exchanges that hold the hedge, the custodians that hold the collateral.

## 8. Regulatory frames (verify the current text)

- **United States: the GENIUS Act**, signed on 18 July 2025. Permitted payment stablecoin issuers must hold identifiable reserves at least one to one in specified assets: US currency, demand deposits at insured depository institutions, Treasury bills, notes or bonds with a remaining maturity of 93 days or less, certain repurchase agreements, government money market funds, and similar government-issued assets approved by the regulators. Reserves may not be pledged or reused except in limited cases, and issuers may not pay holders interest or yield for holding the coin. The Act takes effect on the earlier of 18 January 2027 and 120 days after the final implementing regulations.
- **European Union: MiCA**, Regulation (EU) 2023/1114. E-money tokens are issued at par value and on the receipt of funds, and redeemed at any time at par value (Art. 49); interest may not be granted on e-money tokens (Art. 50) or asset-referenced tokens (Art. 40); holders of asset-referenced tokens have a right of redemption at all times (Art. 39).
- **Elsewhere.** Fix the user's jurisdiction and verify its rules; mark what you could not verify.

## 9. Attestations, audits and what they do not cover

An attestation reports, at a point in time, on a statement by management about the reserves. It does not show the composition between attestation dates, encumbrances it was not asked about, or the issuer's other liabilities. An audit of the financial statements covers a period and the whole balance sheet. For each report record the accountant, the standard, the date, exactly what was examined, and any qualification.

## 10. Graph pattern and checklist

Facts from the report (amounts by asset class, date, supply) feed `deduction.computation` steps (formula in `formal`) that conclude coverage claims; the eligibility rule turns total coverage into eligible coverage. Model-checking traces are `evidence` with role `trace`, which together with the model-fidelity `assumption` and the invariant `rule` feed a `deduction.model_checking` step. Objections ("the extra assets are high quality", "only trusted partners can fast-mint") are answered by evidence or left visibly open. Gaps: composition between report dates, liabilities, the legal standing of holders in insolvency.

Checklist: design type; dated supply on every chain; reserves by class, custodian and maturity; total and eligible coverage; liquidity ladder; encumbrance and segregation; mint authority, allowances, caps, pause, freeze, upgrades, bridges; the issuance invariant model-checked and tested; redemption terms and peg history; the attestation's scope and date; the applicable rules.
