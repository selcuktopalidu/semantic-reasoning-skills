# Finance methods

## Contents
1. Consistency checks
2. Core formulas
3. Ratio definitions
4. Earnings quality and distress indicators
5. Valuation practice
6. Scenarios, stress tests and risk
7. Inflation and currencies
8. Decision support
9. Behavioural traps
10. Graph pattern

## 1. Consistency checks (run before any interpretation)

- Balance sheet: total assets = total liabilities + equity, for every period.
- Cash: opening cash + operating + investing + financing cash flows (+ FX effect) = closing cash.
- Equity roll-forward: opening equity + profit − dividends ± other comprehensive income ± share issues and buy-backs = closing equity.
- Sums: segments, quarters and line items add up to reported totals.
- Recompute every growth rate, margin, per-share figure and percentage you were given.
- Units and scale: thousands vs millions, currency, fiscal-year ends, restated vs original figures.

## 2. Core formulas

- Net present value: NPV = Σₜ CFₜ / (1 + r)ᵗ − I₀. Internal rate of return: the r with NPV = 0 (may not exist or be unique when cash flows change sign more than once; then use NPV or modified IRR).
- CAPM: E[rᵢ] = r_f + βᵢ (E[r_m] − r_f).
- WACC = E/(D+E) · r_E + D/(D+E) · r_D · (1 − tax rate), with market-value weights.
- Free cash flow to the firm: FCFF = EBIT (1 − t) + depreciation and amortisation − capital expenditure − increase in net working capital.
- Free cash flow to equity: FCFE = FCFF − interest (1 − t) + net borrowing.
- Gordon growth terminal value: TV = CF_{n+1} / (r − g), valid only for g < r and g at or below long-run nominal growth.
- Annuity: PV = C · [1 − (1 + r)⁻ⁿ] / r. Loan payment: C = P · r / [1 − (1 + r)⁻ⁿ].
- Effective annual rate from a nominal rate with m periods: (1 + i/m)ᵐ − 1.
- Fisher: (1 + nominal) = (1 + real)(1 + inflation).

## 3. Ratio definitions

| family | ratio | definition |
|---|---|---|
| liquidity | current ratio | current assets / current liabilities |
| | quick ratio | (cash + short-term investments + receivables) / current liabilities |
| leverage | debt / equity | interest-bearing debt / equity |
| | net debt / EBITDA | (debt − cash) / EBITDA |
| | interest cover | EBIT / interest expense |
| profitability | gross, operating, net margin | gross profit, EBIT, net income / revenue |
| | ROA, ROE, ROIC | net income / assets; net income / equity; NOPAT / invested capital |
| efficiency | asset turnover | revenue / average total assets |
| | DSO, DIO, DPO | receivables / revenue × 365; inventory / COGS × 365; payables / COGS × 365 |
| | cash conversion cycle | DSO + DIO − DPO |
| market | P/E, EV/EBITDA, P/B, dividend yield | price / EPS; enterprise value / EBITDA; price / book value per share; dividend / price |

DuPont: ROE = (net income / revenue) × (revenue / assets) × (assets / equity). Use averages of opening and closing balances for flow-to-stock ratios and say so.

## 4. Earnings quality and distress indicators

- Accruals: net income − operating cash flow; scaled by average total assets (Sloan, 1996). Persistently high accruals predict lower future earnings.
- Receivables or inventory growing much faster than revenue; rising DSO; falling allowance for doubtful accounts; capitalisation of costs that peers expense; frequent "one-off" items; large related-party sales; changes of auditor or accounting policy; qualified opinions and key audit matters.
- Beneish M-score (1999) combines eight indices (days sales in receivables, gross margin, asset quality, sales growth, depreciation, SG&A, leverage, total accruals) to flag possible earnings manipulation; use the published coefficients and treat the score as a screening signal, never as proof.
- Altman Z-score (1968, public manufacturing firms): Z = 1.2 X₁ + 1.4 X₂ + 3.3 X₃ + 0.6 X₄ + 1.0 X₅, with X₁ working capital / total assets, X₂ retained earnings / total assets, X₃ EBIT / total assets, X₄ market value of equity / total liabilities, X₅ sales / total assets; conventional zones Z above 2.99 (safe), 1.81–2.99 (grey), below 1.81 (distress). Other variants exist for private and non-manufacturing firms; say which one you use.

Each indicator is evidence with some likelihood ratio for "earnings are overstated" or "distress", not a verdict. Put the rival hypotheses in one group.

## 5. Valuation practice

- Reconcile the three statements in the forecast; growth requires reinvestment (g ≈ reinvestment rate × return on capital).
- Show the terminal value's share of total value; above about three quarters, the valuation is mostly an assumption about the far future.
- Two-way sensitivity table (for example discount rate × terminal growth); report the range, not only the base case.
- Multiples: same industry, similar growth, risk and margins; check for outliers and for accounting differences.
- Cross-check DCF against multiples and against what the market price implies (reverse DCF: which growth justifies today's price?).

## 6. Scenarios, stress tests and risk

Define scenarios by their drivers (volumes, prices, rates, FX), not by adjectives. Stress the binding constraints: covenants, refinancing dates, liquidity runway. Volatility and VaR describe ordinary variation and understate tail risk; add expected shortfall or explicit stress scenarios. Distinguish risk (known distribution) from uncertainty in Knight's sense (unknown distribution) and from ambiguity in the model itself.

## 7. Inflation and currencies

Under high inflation, nominal growth and nominal profits mislead. IAS 29 (financial reporting in hyperinflationary economies) restates statements in the measuring unit current at the reporting date; one of its indicators is cumulative three-year inflation approaching or exceeding 100 %. Compare real growth, real returns, and figures in a stable currency, and state the deflator or exchange rate and its date.

## 8. Decision support

Expected value with the full distribution of outcomes; downside and liquidity constraints first; utility or risk tolerance stated by the user, not assumed. Multi-criteria choices: weighted sum when criteria trade off linearly; OWA to express optimism or pessimism; fuzzy TOPSIS (see fuzzy-logic.md) when ratings are linguistic. Always show how the ranking changes with the weights.

## 9. Behavioural traps

Overconfidence, anchoring on purchase price, loss aversion and the disposition effect, recency, herding, narrative fallacy, hindsight bias, survivorship bias in fund and strategy track records, confusing a good outcome with a good decision.

## 10. Graph pattern

Data (with source and date) → identity checks (steps with `deduction.computation`) → ratios and trends → hypothesis group explaining any anomaly (evidence with likelihood ratios) → valuation or risk claim with sensitivity → decision step against the user's constraints → actions and gaps (missing filings, notes, management guidance). Assumptions such as the discount rate and terminal growth are `assumption` nodes, visible in the answer.
