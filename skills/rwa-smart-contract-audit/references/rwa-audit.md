# Auditing tokenized real-world assets

## Contents
1. Two ledgers and the link between them
2. The legal wrapper and the holder's claim
3. Who may hold: eligibility and transfer restrictions
4. Issuance, redemption and net asset value
5. Distributions and corporate actions
6. Custody, reconciliation and attestations
7. Privileged powers in regulated tokens
8. Regulatory pointers (verify the current text)
9. Graph pattern
10. Checklist

## 1. Two ledgers and the link between them

A tokenized asset is a claim recorded twice: as balances on a chain, and in the register of an issuer or transfer agent, the books of a fund and the records of a custodian. The audit asks whether the two records stay consistent under every operation, and which one prevails when they do not (the "golden record"). For each right the token is meant to carry — an ownership share, a redemption right, income, a vote, a rank in insolvency — name three things: the on-chain mechanism that represents it, the off-chain process that honours it, and the document that defines it. A right with no off-chain process behind it is a promise; a process with no on-chain trigger depends on someone remembering to run it.

## 2. The legal wrapper and the holder's claim

Find out what the token legally is: a unit of a fund, a note issued by a special purpose vehicle, a share, a tokenized deposit, a contractual claim against a platform, or direct title to an asset. Then ask against whom the holder's claim runs, whether the vehicle is bankruptcy-remote, which law governs, how transfers on chain become transfers in law (some regimes require entry in a register kept off chain), and what happens to holders if the issuer, the platform or the custodian fails. The sources are the offering documents, the terms, the register rules and any legal opinions. A token can be technically flawless and legally empty; say which questions need counsel rather than answering them.

## 3. Who may hold: eligibility and transfer restrictions

Eligibility rules come from law and from the offering: identity and anti-money-laundering checks, investor categories (qualified, accredited, professional), permitted jurisdictions, sanctions screening, caps on the number of holders, lock-up periods. A restriction holds only if it holds on every path that changes balances or allowances:

- `transfer` and `transferFrom` (approve-and-pull), and signature approvals (`permit`);
- `mint`, `burn`, forced transfers and recovery of lost wallets;
- bridges and wrappers, which make a contract the holder on one chain and mint a claim on another;
- integrations: a pool, vault or escrow that holds the token is a holder too.

In OpenZeppelin Contracts 5 every balance change passes through the internal `_update` function, so a check placed there covers all of these; overriding only `transfer` leaves `transferFrom` open. Check also how revocations reach the chain: an investor whose eligibility lapses off chain should not keep receiving tokens because the on-chain registry was not updated.

## 4. Issuance, redemption and net asset value

Draw the subscription and redemption flows step by step: request on chain, cut-off time, settlement of the asset or cash off chain (often a day or two later), mint or burn on chain, payment. Questions: at what price (net asset value per unit, and as of which time), rounded in whose favour; who computes the NAV, who publishes it, by what path it reaches the contract (an oracle, a signed update, an administrator's call), how often, and what the contract does when it is late, zero or implausible; what happens when markets are closed. A product that promises instant redemption on chain against an asset that settles in days carries a liquidity mismatch, and with it the run dynamics of Diamond and Dybvig (1983). Asynchronous request-then-claim interfaces such as ERC-7540 make the delay explicit; multi-step flows can be model-checked with `scripts/model_audit.py` (see `references/smart-contract-security.md`, §8).

## 5. Distributions and corporate actions

Income can reach holders by a rising price per unit (accumulating), by rebasing balances, or by separate distributions. For distributions, check the record date and the snapshot (who is paid when tokens move around it), payments to frozen or ineligible holders, tax withholding, and what happens to unclaimed amounts. For rebasing tokens, check every integration that caches balances.

## 6. Custody, reconciliation and attestations

Who holds the underlying asset, in what kind of account, segregated from whom, with what sub-custodians. The basic reconciliation is that tokens outstanding, on every chain, never exceed the units held for the holders; check how often it is done, by whom, and whether the result is published. Proof-of-reserve feeds report a number on chain; they are only as reliable as the process and the signer behind them. An attestation is a point-in-time assurance report on a statement by management; it is not an audit of the financial statements and says nothing about the days between attestations.

## 7. Privileged powers in regulated tokens

Regulated tokens need powers that permissionless tokens avoid: freezing addresses (sanctions, court orders), forced transfers (court orders, errors), recovery of tokens from a lost wallet, pausing, minting, replacing the compliance rules, upgrading the contract. They are legitimate, and they are also the largest attack surface. For each one record who holds it, under what threshold and delay, what it logs, and whether each use must be tied to a documented legal basis. A single key that can force-transfer every holder's tokens is a finding even when the power is intended; the remedy is a multisig with independent signers, a timelock where the law allows one, and an audit trail.

## 8. Regulatory pointers (verify the current text)

- **United States.** Whether a token is a security turns on the investment-contract test of *SEC v. W. J. Howey Co.*, 328 U.S. 293 (1946), and on the instrument it represents; tokenized funds remain subject to the rules of their fund type.
- **European Union.** Crypto-assets that qualify as financial instruments fall under MiFID II and the other financial-services rules, not under MiCA (Regulation (EU) 2023/1114); the DLT Pilot Regime, Regulation (EU) 2022/858, lets market infrastructures trade and settle tokenized instruments under adjusted rules.
- **Everywhere.** Sanctions and anti-money-laundering rules apply to who may hold and receive.

Record the frame the user fixes and check the controls against it; do not give legal advice.

## 9. Graph pattern

`entity` nodes for the issuer, vehicle, custodian, transfer agent, oracle operator and each contract, linked by `relates` edges (records, honours, publishes, custodies). Each right is a `claim` supported by a step whose premises are on-chain evidence, off-chain evidence and the defining rule; a half that cannot be verified is a `gap` linked to the claim. Code findings follow the code-audit pattern: evidence nodes with quoted code, the violated rule, a step with a `why`, the strongest mitigation as an objection answered (or not) by evidence, and a fix as an `action`.

## 10. Checklist

- The token's legal nature, the holder's counterparty, governing law, insolvency treatment.
- The golden record and how the two ledgers are reconciled.
- Eligibility enforced on every balance- and allowance-changing path, including integrations.
- Subscription and redemption flow, cut-offs, settlement lag, liquidity mismatch.
- NAV source, path, frequency, staleness and bounds checks; rounding direction.
- Distributions: record dates, snapshots, frozen holders, unclaimed amounts.
- Custody, segregation, reconciliation of supply with units held, attestations and their dates.
- Every privileged power with its holder, threshold, delay, logging and legal basis.
- Upgradeability and the storage layout across versions.
- The general and chain-specific checks of `references/audit-checklists.md` and `references/smart-contract-security.md`.
