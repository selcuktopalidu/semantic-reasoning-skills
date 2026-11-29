# Auditing smart contracts for Sharia compliance

The rulings themselves, the methods of reasoning with them and the screening ratios are in `references/islamic-finance-methods.md`; this file maps them onto code.

## Contents
1. Two audits in one
2. From contract type to code
3. Riba in code
4. Gharar and jahala in code
5. Maysir in code
6. Substance over form
7. Assets, screening and purification
8. Governance of the terms
9. Digital assets: positions differ
10. Graph pattern and checklist

## 1. Two audits in one

A Sharia-compliant smart contract must be a sound program and a faithful implementation of a permissible contract. The first audit is the security review of `references/smart-contract-security.md`. The second reads what the code actually does with money, ownership and risk, and compares it with the conditions of the contract the product claims to be. The code settles the facts; the rulings are those of the standard the user fixes (AAOIFI's Shari'ah Standards, a national Sharia authority, the product's own board). The skill applies published standards; it does not issue fatwas.

## 2. From contract type to code

| contract (AAOIFI standard) | what the standard requires | what to check in the code |
|---|---|---|
| mudaraba (No. 13) | profit shared by a ratio of actual profit agreed at contracting; losses fall on the capital, unless the manager was negligent or in breach; the manager guarantees neither capital nor profit | payouts computed from realised profit times the ratio; no fixed rate on capital; losses written down pro rata; the ratio cannot be changed by one side; no guarantee function |
| musharaka (No. 12) | profit by the agreed ratio, losses in proportion to capital | loss allocation by contribution; exit pricing |
| murabaha (No. 8) | the seller owns and possesses the asset before selling it; cost and mark-up disclosed; the price is fixed once the sale is made | ownership or custody of the asset recorded before the sale event; price immutable after the sale; no increase for late payment |
| late payment (No. 3) | a debtor who delays may be required to give to charity; the creditor may not profit from the delay | penalties routed to a charity address, never to the creditor or the pool |
| ijara (No. 9) | the lessor owns the asset and bears the risks of ownership; rent known for each period | who bears loss of the asset; rent schedule; what happens if the asset is destroyed |
| salam and istisna (Nos. 10, 11) | specified goods; in salam the price is paid in full at contracting | payment timing; specification fields |
| sukuk (No. 17) | holders own undivided shares in assets, usufructs or projects, and returns come from them | tokens linked to identified assets; distributions from their income; no repurchase at a guaranteed nominal value by the manager |
| loan, qard (No. 19) | repaid without any stipulated increase | fees on loans, including flash loans, beyond actual cost |
| currency and gold (Nos. 1, 57) | exchange settled on the spot, hand to hand; gold for gold or currency for the same currency in equal amounts | atomic settlement of both legs in one transaction; no deferred leg; gold tokens backed by allocated, identified metal |
| takaful (No. 26) | participants contribute to a fund as donation (tabarru'); the operator is paid a fee or a profit share; surplus belongs to the participants | the participants' fund separate from the operator's; surplus rules |

Standard No. 57 adds that no current futures or forward contracts on gold are considered compliant. Where a standard is silent, or a body other than AAOIFI is the reference, state the rule you apply and its source.

## 3. Riba in code

- A fixed or minimum rate paid on capital or principal (an APY, a per-block accrual on deposits), whatever it is called.
- Income from interest-bearing protocols or tokens: lending pools, interest-bearing receipt tokens, tokenized Treasury bills that pay interest.
- Late fees that accrue to the creditor or the pool.
- Loan fees above actual cost.
- If the tokens are treated as money, exchanges between them follow the rules of exchange (spot settlement, and equal amounts when they stand for the same currency).
- Rebasing balances whose growth comes from interest.

## 4. Gharar and jahala in code

- Prices, profit ratios, fees or payout formulas that an administrator can change after contracting, directly or through an upgrade: the counter-value is then unknown at the time of the contract.
- Payouts that depend on oracle values with no defined bounds or fallback.
- Selling what is not owned or possessed (synthetic claims on assets that nobody holds).
- Contingent payouts that work as insurance outside a takaful structure.
- Redemption rights that the documents do not define.

Minor gharar is tolerated (al-Darir 1997). Grade it with a fuzzy predicate ("excessive gharar": μ from the size of the uncertain element relative to the contract and how far it is avoidable) rather than flagging every uncertainty.

## 5. Maysir in code

Lotteries and prize pools, including "no-loss" lotteries whose prizes come from pooled interest (riba and maysir together); leveraged speculation and perpetual futures; any payout decided by chance in exchange for a stake.

## 6. Substance over form

Article 3 of the Ottoman civil code, the Majalla (Mecelle), states the maxim that in contracts effect is given to intentions and meanings, not to words and forms. A contract called mudaraba that guarantees a fixed return is in substance a loan with an increase; a "fee" that grows with time and principal is interest; a "gift" that is a condition of a loan is an increase on the loan. In the graph, put the label (white paper, function and variable names) and the behaviour (quoted code) side by side, and let the step that classifies the contract cite the behaviour; the label enters as an objection.

## 7. Assets, screening and purification

What the contract invests in must be permissible. Screening of tokens and companies looks at the business activity and at financial ratios (Standard No. 21; see `references/islamic-finance-methods.md`, §8). In code: an allow-list of screened assets, enforced on every path that moves funds, with a record of who may change it; non-compliant income computed and routed to charity by code, with the computation visible; zakat features where they are promised.

## 8. Governance of the terms

A Sharia board's approval should cover the deployed bytecode and every later change, not only the white paper. On chain this means: upgrades and parameter changes behind a timelock and a multisig or veto held by the board; a published hash of the board's resolution tied to the code version; events that log every change; and an exit for users, at a defined value, before new terms apply to them. Terms that one party can change at will undermine the mutual consent on which every contract rests.

## 9. Digital assets: positions differ

Positions on crypto-assets are tied to particular assets, uses and dates, not to "crypto" as a whole. Egypt's Dar al-Ifta held Bitcoin impermissible in 2017. Turkey's Presidency of Religious Affairs (Diyanet) stated in November 2017 that buying and selling virtual currencies was not religiously appropriate at that stage. Indonesia's Council of Ulama (MUI), at its seventh Ijtima' Ulama (9–11 November 2021), held that using cryptocurrency as currency is impermissible (gharar, harm, and conflict with Indonesian currency law), that crypto-assets traded as commodities are invalid because of gharar, harm and gambling and because they lack the conditions of a tradable good, and that a crypto-asset which meets those conditions, with an underlying and a clear benefit, may be traded. Malaysia's Securities Commission Shariah Advisory Council resolved in July 2020 that investing and trading in digital currencies and digital tokens on registered digital asset exchanges is permissible in principle, subject to the conditions of its resolution, and the Perlis state religious council had considered in 2018 that digital assets such as Bitcoin have value and may be traded in a permissible way. Report the position of the authority the user follows, with its date, and say where others disagree.

## 10. Graph pattern and checklist

Rule nodes cite the standard and its number; where bodies or schools differ, each position is its own rule node with its source, and the conclusion says which it follows. Evidence nodes quote the code. A `deduction.subsumption` step classifies the behaviour; the label is an `objection` answered by the behaviour and the Majalla maxim; findings are claims or conclusions with their severity; remedies are `action` nodes that name the standard they satisfy. Gaps: whether the board reviewed the deployed code, the off-chain assets behind the tokens, the user's chosen authority.

Checklist: the standard and authority; the claimed contract type; where funds go and what they earn; how payouts are computed; who bears losses; when ownership passes; late-payment handling; who can change which term, and how; asset allow-lists; purification; zakat; the board's review of the deployed code; the security review.
