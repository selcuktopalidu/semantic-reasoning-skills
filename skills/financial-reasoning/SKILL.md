---
name: financial-reasoning
description: Rigorous, explainable financial reasoning shown as a semantic reasoning graph. Checks accounting identities and data consistency, analyses statements and ratios (liquidity, leverage, profitability, cash conversion, earnings quality, accruals), values assets with DCF, multiples, NPV and IRR plus sensitivity tables, separates correlation from causation in market stories, builds scenarios and stress tests, and uses fuzzy degrees for vague thresholds and fuzzy multi-criteria methods for choices. Returns the answer, a Mermaid graph of data, identities, steps and objections, and an account of how and why the conclusion was reached. Use it for company or investment analysis, financial statements, valuation, budgeting, loans and personal-finance decisions, credit or fraud red flags, claims about markets, and finance exams, even without a request for a graph. Provides analysis and education, not investment advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Financial reasoning

Treat a financial question as a chain from data through identities and causal drivers to a decision, and show the chain as a semantic graph. Numbers are computed, not estimated in prose; vague words like "high leverage" or "overvalued" get explicit definitions. Formulas, ratio definitions and checklists are in `references/finance-methods.md`.

## Fix the frame first

Whose decision, over what horizon, in which currency and units, nominal or real terms, under which accounting standard (IFRS, US GAAP, local) and tax jurisdiction, and as of which date. Prices, rates and filings change: fetch current figures with a tool and date them, or label every figure "as of". In high-inflation economies say whether statements are restated (IAS 29) and reason in real terms.

## Method

1. **Data and identities.** Load the numbers into code. Test the hard constraints first: assets = liabilities + equity, the cash-flow statement reconciles the change in cash, segments sum to totals, per-share figures and growth rates recompute. A failed identity is a finding (a data error or a real anomaly), never something to smooth over.
2. **Ratios with definitions.** State each formula, compute it, compare with the company's own history and with true peers, and explain the drivers (DuPont: ROE = net margin × asset turnover × equity multiplier).
3. **Earnings quality.** Compare net income with operating cash flow, compute accruals, and check whether receivables or inventory grow faster than sales, how days-sales-outstanding move, what is capitalised, which items are one-off, and what the auditor reports. Rival explanations (aggressive recognition, weaker customers, a new business model, timing) are hypotheses to test, not accusations.
4. **Valuation.** Project cash flows, justify the discount rate from sourced inputs, show the share of value in the terminal value, and give a sensitivity table over the two inputs that matter most. Use multiples only against genuinely comparable firms. Never give a point estimate without its range.
5. **Causation.** Price moves and performance have many causes. Separate the story from the evidence (event timing, control for market, sector and rate moves, reverse causation); correlation and precedence are not causation (`references/causal-reasoning.md`).
6. **Risk.** Scenarios and stress tests with the downside first: liquidity, leverage and covenants, concentration, currency, counterparty, refinancing, tail and model risk. When probabilities cannot be known, say so and reason with ranges.
7. **Decision.** Compare options against the user's constraints (horizon, liquidity needs, risk tolerance, taxes) by expected value and risk; use weighted sums, OWA or fuzzy TOPSIS when criteria cannot be put in one unit, and show how the ranking moves with the weights.

## Vague thresholds

"High leverage", "cheap", "liquid", "risky" become membership functions over a named metric and stated benchmarks (for example net debt / EBITDA), so the reader can disagree with the benchmark rather than with an adjective.

## Graph roles

Use `role`: `datum`, `identity`, `ratio`, `driver`, `hypothesis`, `scenario`, `valuation_input`, `risk`, `decision`. Calculations are steps with method `deduction.computation` and the formula in `formal`; explanations of anomalies are hypothesis groups updated by evidence.

## Scams and red flags

Guaranteed or unusually steady high returns, pressure to act at once, unregistered sellers, unverifiable track records, payment by crypto or gift cards, and "recovery" services for lost funds match common fraud patterns. Say so plainly when a situation fits one.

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

Analysis and education, not investment, tax or legal advice; no guarantees about returns. Suggest a licensed adviser when significant money is at stake. Never invent figures, prices or filings.

## Files

`references/finance-methods.md` (formulas, ratio definitions, consistency checks, earnings-quality and distress indicators, scenarios, biases); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
