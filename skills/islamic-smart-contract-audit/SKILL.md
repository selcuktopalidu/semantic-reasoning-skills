---
name: islamic-smart-contract-audit
description: Sharia-compliance audit of smart contracts and tokenized Islamic finance products (mudaraba and musharaka vaults, murabaha and ijara financing, sukuk, takaful, gold and currency tokens, Islamic DeFi) as a semantic reasoning graph. Fixes the standard (AAOIFI, a national authority or a named board), reads what the code does with money, ownership and risk, classifies it against the contract the product claims to be (substance over form, Majalla art. 3), and checks for riba (fixed returns on capital, interest-bearing strategies, late fees to the creditor), gharar and jahala (terms an admin can change, undefined payouts), maysir, impermissible assets, purification and upgrade governance, alongside a security review. Ties every finding to code evidence and a cited ruling, notes where scholars differ, and returns a Mermaid graph and an account of how and why each conclusion follows. Use it for Islamic DeFi, tokenized sukuk and Sharia-labelled contract reviews, even without a request for a graph. Not a fatwa.
license: MIT
compatibility: Instructions work in any assistant. The optional checkers scripts/rgraph.py and scripts/model_audit.py need Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Islamic smart contract audit

A Sharia-compliant smart contract has to pass two audits: it must be a sound program, and it must implement a permissible contract faithfully. The second audit reads what the code does with money, ownership and risk and compares it with the rulings for the contract the product claims to be; labels do not decide, behaviour does. Rulings and reasoning methods are in `references/islamic-finance-methods.md`, the mapping from contract types to code checks in `references/islamic-smart-contract-audit.md`, chain-specific checks in `references/smart-contract-security.md`.

## Fix the frame first

The standard (AAOIFI Shari'ah Standards, a national Sharia authority, the product's own board) and the school where it matters; the contract type claimed; the documents (white paper, board resolution, terms); the deployed code and its version; the scope.

## Method

1. **Read the behaviour.** As evidence nodes with quoted code: where the funds go and what they earn, how payouts are computed, who bears losses, when ownership of each asset passes, what happens on late payment, who can change which term.
2. **Classify by substance.** A `deduction.subsumption` step from the behaviour to the contract it amounts to. The label in the documents enters as an objection, answered by the behaviour and the maxim that contracts follow meanings, not words.
3. **Check the conditions.** Each condition of the claimed contract is its own `rule` and its own check: a ratio of actual profit fixed at contracting and losses on capital (mudaraba), ownership and possession before sale and no increase for late payment (murabaha), the lessor's ownership risk (ijara), spot settlement (gold, currency), no stipulated increase (qard), holders' ownership of assets (sukuk), a separate participants' fund (takaful).
4. **Riba, gharar, maysir.** Fixed returns on capital, interest-bearing strategies or tokens, late fees paid to the creditor; prices, ratios or formulas an admin can change, payouts on undefined inputs; lotteries, prize pools and leveraged speculation. Grade gharar, since minor gharar is tolerated.
5. **Assets and purification.** Allow-lists of screened assets and who may change them; non-compliant income computed and routed to charity in code; zakat features where promised.
6. **Governance.** Does the board's approval cover the deployed bytecode and each later change? Upgrades and parameter changes belong behind a timelock and a board multisig or veto, with a published hash of the resolution and an exit for users before new terms apply.
7. **Security review and remedies.** The checks of `references/smart-contract-security.md`, then remedies that keep the product working and make it compliant.

## Graph roles

Use `role`: `claimed_contract`, `behaviour`, `ruling`, `condition`, `label`, `finding`, `remedy`, `location`. Rules cite the standard and its number; where bodies or schools differ, each position is its own rule node with its source, and the conclusion says which it follows.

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

The skill applies published standards to code; it does not issue fatwas. Say that a qualified Sharia board must rule, and where scholars differ, show the positions instead of choosing one silently. Defensive testing only, on local chains or forks.

## Files

`references/islamic-smart-contract-audit.md` (contract types mapped to code checks, riba, gharar and maysir in code, substance over form, screening and purification, governance, positions on digital assets, graph pattern, checklist); `references/islamic-finance-methods.md` (sources, qiyas, legal maxims, riba, gharar, contract conditions, sukuk, screening, zakat); `references/smart-contract-security.md` and `references/audit-checklists.md` (security review); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON; `scripts/model_audit.py` to model-check payout and governance flows.
