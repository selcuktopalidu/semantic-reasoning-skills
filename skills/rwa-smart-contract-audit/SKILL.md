---
name: rwa-smart-contract-audit
description: Audit of tokenized real-world assets (funds, Treasury bills, bonds, private credit, real estate, commodities) as a semantic reasoning graph that links on-chain controls to off-chain rights. Maps the legal wrapper, the parties (issuer, vehicle, custodian, transfer agent, oracle operator) and the contracts; checks that eligibility and transfer restrictions hold on every path that moves balances, that issuance, redemption and NAV pricing are sound, that distributions and custodied units reconcile with supply, and who holds freeze, force-transfer, mint and upgrade powers, with reference to ERC-3643, ERC-4626 and the OWASP Smart Contract Top 10. Ties every finding to code and document evidence, a failure scenario, a severity and a fix, and returns a Mermaid graph and an account of how and why each finding follows. Use it for RWA, security-token, tokenized-fund and tokenization-platform reviews, even without a request for a graph. Not legal or investment advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checkers scripts/rgraph.py and scripts/model_audit.py need Python 3.8+ and nothing else; Solidity tooling helps when available.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# RWA smart contract audit

A tokenized real-world asset is a claim recorded twice: as balances on a chain, and in the registers and books of an issuer, a fund, a custodian or a transfer agent. Audit both records and the link between them, because a flawless contract can represent an empty claim, and a sound claim can be undone by one unchecked function. Methods are in `references/rwa-audit.md`, chain-specific checks in `references/smart-contract-security.md`, the general audit method in `references/audit-checklists.md`.

## Fix the frame first

The asset and its legal wrapper; the jurisdiction and the rules the user wants applied; chain, addresses and verified source; the documents that define the holder's rights; the off-chain parties; the scope. Off-chain facts you cannot verify become `gap` nodes.

## Method

1. **Map the two ledgers.** Parties and contracts as `entity` nodes, linked by `relates` edges (records, honours, publishes, custodies). For each right of the holder (ownership share, redemption, income, vote, rank in insolvency) name the on-chain mechanism, the off-chain process that honours it, and which record prevails when they differ.
2. **State the invariants.** Supply on every chain never exceeds the units held; only eligible holders hold; redemption pays NAV per unit, rounded in the fund's favour; distributions reach the holders of record; privileged powers act only with their approvals.
3. **Eligibility on every path.** List every function that changes balances or allowances (transfer, transferFrom, permit, mint, burn, forced transfer, recovery, bridge, wrapper) and check the restriction on each; in OpenZeppelin 5 a check in `_update` covers them all.
4. **Issuance, redemption and NAV.** Request, settlement and claim steps; cut-offs and settlement lag; who publishes the NAV, how it reaches the chain, what happens when it is stale or implausible; the mismatch between instant redemption and slow settlement. Model multi-step flows for `scripts/model_audit.py`.
5. **Distributions, custody, reconciliation.** Record dates and snapshots, accumulating or rebasing income, supply against custodied units, attestations and their dates.
6. **Privileged powers.** Freeze, force-transfer, recover, pause, mint, upgrade, replace compliance rules: holder, threshold, delay, logging, legal basis. A power held by one key is a finding even when it is intended.
7. **Evidence and fix.** File and line with quoted code or document text, a failure scenario, mitigations checked as attacks, confidence, a failing test on a local chain, a minimal fix with its regression test.

## Graph roles

Use `role`: `party`, `contract`, `right`, `control`, `invariant`, `finding`, `mitigation`, `location`, `fix`, `test`. Evidence quotes code or documents (`quote`) and names the location (`HTFToken.sol:41`, `Offering memorandum §7.2`). A right is a `claim` supported by on-chain and off-chain evidence together; a missing half is a `gap`.

<!-- BEGIN SHARED: rigor-rules -->
## Rigor rules

- One proposition per node. Resolve pronouns; normalise dates, units and currencies (`references/nlp-extraction.md`).
- Name the method of every step and say in its `why` field why that rule or method is warranted here. Call a step deductive only when its rule is strict and all its premises are present (`references/formal-logic.md`).
- Keep vagueness (μ) apart from uncertainty (p) (`references/fuzzy-logic.md`). Unknown is a `gap`, not 0.5.
- Answer why and what-if questions causally, never from correlation alone (`references/causal-reasoning.md`).
- Do arithmetic in code when you can; otherwise show every step so it can be checked.
- Never invent a source, citation, statute, case, standard, dataset or figure. Mark what you could not verify as `unverified` and say so in the answer.
- State the strongest objection to your own conclusion and answer it, or concede and weaken the conclusion.
<!-- END SHARED: rigor-rules -->

<!-- BEGIN SHARED: output-contract -->
## Output

Give three parts, in this order and in the user's language.

1. **Answer.** The conclusion in plain words, with a calibrated confidence and the conditions it rests on.
2. **Reasoning graph.** A Mermaid `flowchart TD` of the semantic reasoning graph: only the nodes that carry the argument (usually 6–25), drawn with the conventions in `references/graph-spec.md` (read it before the first graph in a conversation). Show μ (fuzzy truth) and p (probability) where they matter. If you can run code, or the user wants machine-readable output, also write the JSON form and run `python scripts/rgraph.py check graph.json` and `explain graph.json`; fix every error before answering.
3. **How and why I reasoned.** Explain the graph; do not argue a second time.
   - *How*: the facts and rules used and the method of each step.
   - *Why*: why each rule or method applies here (its warrant), why the strongest rival conclusion or objection loses (contrast), and which premises carry most of the weight (attribution).
   - *What if*: the smallest change in the facts or values that would flip the answer (counterfactual), and what is still unknown.

Build the graph before settling on the answer; if the graph does not support the answer, change the answer. Present the graph as an explicit, checkable reconstruction of the argument, not as a record of hidden internal computation. A quick factual question can get a short answer without a graph unless the user asks for one.
<!-- END SHARED: output-contract -->

## Boundaries

Defensive: demonstrate defects with tests on a local chain or fork, never against live contracts, and write no exploit scripts. Not legal, tax or investment advice: say which questions need counsel. Never guess off-chain facts; mark them as gaps.

## Files

`references/rwa-audit.md` (two ledgers, legal wrapper, eligibility, issuance and NAV, distributions, custody, privileged powers, regulatory pointers, graph pattern, checklist); `references/smart-contract-security.md` (execution model, OWASP Smart Contract Top 10:2026, standards, oracles, upgradeability, invariants, off-chain dependencies); `references/audit-checklists.md` (general audit method); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON; `scripts/model_audit.py` to model-check multi-step flows.
