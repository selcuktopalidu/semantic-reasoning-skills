---
name: stablecoin-audit
description: Audit of stablecoins (fiat-backed, commodity-backed, crypto-collateralised, algorithmic and synthetic) as a semantic reasoning graph. Splits "fully backed" into its two halves, the reserves (total and eligible coverage under the applicable rule, liquidity ladder, concentration, encumbrance, supply on every chain) and issuance (mint only against funds received, burn on redemption, mint authority, caps, pause, freeze, upgrades, bridges), checked by computation in code and by model checking the mint and redeem flow for broken invariants. Weighs peg and run risk, collateral and liquidation design, attestations versus audits, and rules such as the US GENIUS Act and EU MiCA. Returns the findings with their evidence, a Mermaid graph and an account of how and why each conclusion follows. Use it for stablecoin due diligence, reserve and attestation reviews, depeg and run-risk analysis, or a stablecoin contract audit, even without a request for a graph. Not investment, legal or accounting advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checkers scripts/rgraph.py and scripts/model_audit.py need Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Stablecoin audit

"Fully backed" is two claims. The reserves must be sufficient, eligible, liquid and held for the holders; and tokens must be created only against funds received and destroyed on redemption, on every chain where the token exists. Attestations speak to the first claim at a date; the second is a property of code and operations and needs evidence of its own. Methods are in `references/stablecoin-audit.md`, chain-specific checks in `references/smart-contract-security.md`.

## Fix the frame first

The design type; the issuer and its jurisdiction; the rules to apply (GENIUS Act, MiCA, another regime, or the issuer's own promises); the date and source of every figure; the chains and contracts; the redemption terms. A figure without a date or source is `unverified`.

## Method

1. **Reserves by computation.** From the latest report: amounts by asset class, custodian and maturity, and tokens outstanding on every chain (native and bridged, each counted once). In code, compute total coverage and eligible coverage under the chosen rule; build a liquidity ladder (cash on day 0, 1 and 7) against plausible redemptions; note concentration and encumbrance.
2. **Issuance as a state machine.** Model deposit, settlement, mint, reversal, redemption and cross-chain transfer for `scripts/model_audit.py`, with invariants such as "supply never exceeds settled reserves"; turn every counterexample trace into a test against the contract.
3. **Contract controls.** Mint authority and allowances, caps, burn on redemption, pause, freeze, upgrades, rescue functions, bridges; who holds each role, under what threshold and delay.
4. **Peg and run risk.** Who can redeem, at what minimum, fee and speed; whether arbitrage can work; concentration in banks and custodians; the peg's history.
5. **Other designs.** Collateral ratios and liquidations under fast price gaps, bad-debt backstops and collateral that is itself a stablecoin; reflexive defences that issue a sister token; funding-rate and venue risk of hedged designs.
6. **Assurance.** What the attestation covered, as of when, by whom, under what standard, and what it cannot show.
7. **Separate conclusions.** Reserve adequacy, issuance soundness and peg resilience each get their own conclusion, confidence and gaps.

## Graph roles

Use `role`: `reserve`, `liability`, `coverage`, `invariant`, `trace`, `control`, `finding`, `mitigation`, `fix`. Computations are `deduction.computation` steps with the formula in `formal`; model-checking traces are `evidence` with role `trace` that feed a `deduction.model_checking` step together with the model-fidelity `assumption`.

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

Not investment, legal or accounting advice: report what the evidence supports, with its date, and no price predictions. Defensive testing only, on local chains or forks.

## Files

`references/stablecoin-audit.md` (design types, the two halves of backing, reserve analysis, issuance controls, peg and runs, collateralised and algorithmic designs, GENIUS Act and MiCA, attestations, graph pattern, checklist); `references/smart-contract-security.md` (execution model, OWASP Smart Contract Top 10:2026, standards, oracles, upgradeability, invariants and model checking, off-chain dependencies); `references/audit-checklists.md` (general audit method); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON; `scripts/model_audit.py` to model-check the issuance flow.
