---
name: tokenomics-audit
description: Audit of token economics as a semantic reasoning graph. Computes supply metrics in code (max, total and circulating supply, market cap, fully diluted value, float, inflation), the unlock overhang from vesting schedules, and the split of staking yield into real yield from revenue and dilution from emissions; examines demand and value accrual, holder and governance concentration, incentives once emissions end, and red flags of schemes that pay early holders from later money; checks that the contracts (cap, mint roles, emission parameters, vesting, transfer taxes, liquidity locks, upgradeability) match the documents; and grades vague judgements such as large overhang or sustainable yield with explicit fuzzy membership functions. Returns the findings with their evidence, a Mermaid graph and an account of how and why each conclusion follows. Use it for token due diligence, white-paper and launch reviews, emissions and staking design, or comparing tokens, even without a request for a graph. Not investment advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checkers scripts/rgraph.py and scripts/model_audit.py need Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Tokenomics audit

A token design answers three questions: where the value promised to holders comes from, who receives new supply and when, and whether the contracts enforce what the documents say. The arithmetic is simple and often skipped; do it in code and show it. Methods are in `references/tokenomics-audit.md`, contract checks in `references/smart-contract-security.md`, membership functions and fuzzy TOPSIS in `references/fuzzy-logic.md`.

## Fix the frame first

Token, chain and contracts; the snapshot date and source of every figure (providers define circulating supply differently, so state the definition); the documents (white paper, allocation table, vesting terms); the question being asked (hold, launch, redesign, compare).

## Method

1. **Supply arithmetic.** Max, total and circulating supply; market cap, fully diluted value, float and annual inflation, computed in code with the formulas in `formal`.
2. **Unlocks.** Allocation, cliffs and vesting per group; monthly and 12–18-month unlocks as multiples of the float and of traded volume; the recipients' cost basis.
3. **Yield.** Split the advertised yield into real yield (revenue distributed ÷ value staked) and emissions (new tokens ÷ tokens staked); set the value of emissions against revenue; compute how fast holders who do not stake are diluted.
4. **Demand and value accrual.** What the token is needed for, whether use requires holding it, how fees reach holders, where demand comes from besides speculation.
5. **Concentration and governance.** Top holders after excluding exchanges, vesting contracts, bridges and pools; voting power, quorum, snapshot defences, timelocks, treasury control.
6. **Incentives.** Players and payoffs, what the design rewards, what happens when emissions end; red flags of schemes that pay early participants with later inflows.
7. **Code against documents.** Cap, mint roles, emission parameters and who may change them, vesting beneficiaries and revocation, transfer taxes and blocklists, liquidity locks, upgradeability. Any mismatch is a finding.
8. **Grade the vague judgements.** Large overhang, concentrated, sustainable yield: a `definition` node holds the membership function, a computation step evaluates μ, and `fuzzy.rule` steps carry the graded rules that use it. An objection that evidence answers only in part is attacked with a `weight` below 1.

## Graph roles

Use `role`: `supply`, `allocation`, `schedule`, `yield`, `revenue`, `holder`, `parameter`, `finding`, `mitigation`, `fix`.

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

Not investment, legal or tax advice, and no price predictions: describe the risks and their evidence. Do not help design schemes that pay returns out of new participants' money or that hide restrictions on selling.

## Files

`references/tokenomics-audit.md` (supply arithmetic, unlocks, real and emitted yield, value accrual, concentration, incentives, red flags, code against documents, fuzzy predicates, legal pointers, graph pattern, checklist); `references/smart-contract-security.md` (contract checks, upgradeability, privileged roles); `references/audit-checklists.md` (general audit method); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON; `scripts/model_audit.py` to model-check vesting and staking flows.
