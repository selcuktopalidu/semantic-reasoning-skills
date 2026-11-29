# Auditing tokenomics

## Contents
1. The questions
2. Supply arithmetic
3. Unlocks and vesting
4. Yield: real, emitted and diluted
5. Demand and value accrual
6. Concentration and governance
7. Incentives and equilibria
8. Red flags of value-transfer schemes
9. Code against documents
10. Vague judgements as fuzzy predicates
11. Legal pointers (verify)
12. Graph pattern and checklist

## 1. The questions

Where does the value that holders are promised come from? Who receives new supply, and when? Do the contracts enforce what the documents say? Most failures of token designs are visible in simple arithmetic that nobody did; do it in code and show it.

## 2. Supply arithmetic

- **Max supply**: the cap, if the code enforces one (otherwise there is no cap, whatever the documents say).
- **Total supply**: minted minus burned.
- **Circulating supply**: total minus tokens that are locked, unvested or held by the treasury. Data providers define it differently, so state the definition and its source.
- **Market cap** = price × circulating supply; **fully diluted value (FDV)** = price × max supply (or total supply if uncapped); **float** = circulating ÷ max supply; **annual inflation** = tokens issued per year ÷ circulating supply.

A large gap between FDV and market cap means that most of the supply has not reached the market yet; it is a schedule to examine, not a valuation.

## 3. Unlocks and vesting

Allocation by group (team, investors, treasury, ecosystem, community, liquidity), each with a cliff and a vesting schedule. Compute the monthly unlock as a share of today's float and the cumulative unlock over the next 12–18 months as a multiple of the float; compare the monthly unlock with typical traded volume and order-book depth. Ask who receives the tokens and at what cost basis (early investors who paid little can sell at a profit at almost any price), whether vesting is enforced by an on-chain contract or only promised, and whether it can be revoked or accelerated.

## 4. Yield: real, emitted and diluted

Split every advertised yield by its source:

- **real yield** = revenue distributed to stakers per year ÷ value staked;
- **emission yield** = new tokens paid to stakers per year ÷ tokens staked;
- third-party incentives, which end.

Emissions are not income: they transfer value from holders who do not stake to those who do, by dilution. If C tokens circulate and E are emitted to stakers in a year, a holder who does not stake keeps the same tokens but a share smaller by the factor C ÷ (C + E). Compare the value of emissions with revenue; a ratio far above one means the protocol pays out much more in new tokens than it earns.

## 5. Demand and value accrual

What the token is needed for (fees, collateral, governance, access), whether using the protocol requires holding the token or only routing through it, how fees reach holders (fee switch, buyback and burn, revenue share), and how fast tokens change hands. Catalini and Gans (2020) explain what a blockchain changes economically (the costs of verification and of networking); Cong, Li and Wang (2021) model how adoption and the token's use determine its value; Howell, Niessner and Yermack (2020) study token sales.

## 6. Concentration and governance

Top holders after excluding exchange wallets, vesting contracts, bridges and pools; a concentration measure (share of the top ten, Gini, or the smallest number of holders that together control a majority). Governance: quorum, voting-power concentration, delegation, defences against flash-loan voting (snapshots), timelocks, and who controls the treasury.

## 7. Incentives and equilibria

Name the players (holders, stakers, liquidity providers, borrowers, insiders, validators) and their payoffs, and ask what the design rewards in equilibrium: liquidity that leaves when emissions end, insiders who sell into rewards, voters who sell their votes. Vote-escrow designs (lock longer for more votes and rewards) and markets for votes change the payoffs again. State the assumptions of any model you use.

## 8. Red flags of value-transfer schemes

Returns promised regardless of revenue; referral rewards paid from new deposits (Bartoletti et al. 2020 study Ponzi schemes on Ethereum); withdrawals that become harder when inflows slow; trading volume inflated by wash trading (Cong, Li, Tang and Yang 2023); minting by an owner with no cap; unlocks that exist only in a document; liquidity that the team can withdraw; hidden transfer taxes; code that blocks selling.

## 9. Code against documents

The cap; mint roles; emission parameters and who can change them; vesting beneficiaries, cliffs, durations and revocation; transfer taxes, blocklists and pause; liquidity locks; the treasury multisig; upgradeability (a proxy means that every rule above can change). A difference between code and document is a finding in itself.

## 10. Vague judgements as fuzzy predicates

"Large overhang", "concentrated", "sustainable yield" and "low float" are vague; define each with a membership function in a `definition` node, evaluate μ in a `deduction.computation` step (the grading is arithmetic once the function is fixed), let graded rules that use it ("the larger the overhang, the heavier the selling") be `fuzzy.rule` steps with a `strength` below 1, and keep μ apart from probabilities (`references/fuzzy-logic.md`). Starting points, to adjust and justify:

- overhang u = unlocks due within 18 months ÷ today's float: μ_large(u) = 0 for u ≤ 0.25, (u − 0.25) ÷ 0.75 between, 1 for u ≥ 1;
- concentration h = share of the top ten holders after exclusions: μ_concentrated(h) = 0 for h ≤ 0.2, (h − 0.2) ÷ 0.4 between, 1 for h ≥ 0.6;
- coverage r = revenue distributed ÷ value of emissions: μ_sustainable(r) = 0 for r ≤ 0.2, (r − 0.2) ÷ 0.8 between, 1 for r ≥ 1.

To compare several tokens on several criteria, use fuzzy TOPSIS as described in `references/fuzzy-logic.md`.

## 11. Legal pointers (verify)

Whether a token is a security depends on the jurisdiction. In the United States the investment-contract test of *SEC v. W. J. Howey Co.*, 328 U.S. 293 (1946), asks about an investment of money in a common enterprise with an expectation of profits from the efforts of others. In the European Union, MiCA (Regulation (EU) 2023/1114) requires a crypto-asset white paper for offers to the public of crypto-assets other than asset-referenced and e-money tokens. Guidance changes; mark what you could not verify and do not give legal advice.

## 12. Graph pattern and checklist

Dated facts with sources (supply, price, schedule, staking parameters, revenue) feed `deduction.computation` steps; identities such as "emissions are dilution, not income" are `rule` or `definition` nodes; vague judgements go through `definition` nodes, a computation of μ and `fuzzy.rule` steps. The strongest objection ("insiders may hold", "revenue will grow") is an `objection`, and evidence that answers it only in part attacks it with a `weight` below 1, so the conclusion keeps a calibrated value. Gaps: order-book depth, off-chain agreements, the cost basis of insiders.

Checklist: definitions and sources of every supply figure; market cap, FDV and float; unlocks by month and as a multiple of the float; real and emission yield, emission value against revenue, dilution of non-stakers; demand and value accrual; concentration and governance; incentives when emissions end; red flags; code against documents; fuzzy grades with their membership functions.
