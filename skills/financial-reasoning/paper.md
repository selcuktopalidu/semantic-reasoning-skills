# Identities, Accruals and Vague Thresholds: A Semantic-Graph Skill for Explainable Financial Reasoning

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-04 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

A financial judgment rests on premises of very different standing: accounting identities that cannot fail, empirical regularities that usually hold, explanations of anomalies that compete with one another, and decisions taken under risk or under uncertainty that resists probabilities. Prose analyses blend these layers, and language-model assistants add a further hazard, arithmetic done in words. This report presents a financial-reasoning skill that makes an assistant separate the layers in a semantic reasoning graph: identities and ratios are computed steps with their formulas, empirical regularities are defeasible rules applied with a stated strength, rival explanations of an anomaly are hypotheses updated by evidence, vague notions such as "high accruals" or "high leverage" are fuzzy predicates over named metrics, and decisions are compared against the user's constraints with explicit sensitivity. A worked case on earnings quality shows how the graph supports a calibrated conclusion — earnings quality is likely low — while declining to name a cause the evidence does not yet determine, and how the computed explanations identify what an analyst should verify next.

**Keywords:** financial statement analysis; earnings quality; accruals; fuzzy logic; multi-criteria decision making; explainable AI; large language models

---

## 1. Introduction

Financial questions invite confident narratives. A company's shares fell because of the interest-rate decision; a fund outperformed because of its manager's skill; profits rose, so the business is healthy. Each of these may be true, but each mixes facts, regularities and causal claims of very different reliability, and the reader cannot tell which part carries the conclusion. Domain-specific language models have improved fluency on financial text (Wu et al., 2023), yet fluency is precisely what makes an unsupported narrative persuasive.

The skill described here imposes a discipline on such narratives using the semantic reasoning graph of the framework report (Topal, 2026a). Its central idea is that the premises of a financial argument should be typed by their standing, because their standing determines how they may be used and how they can fail.

## 2. Four layers of a financial argument

**Identities.** Assets equal liabilities plus equity; opening cash plus the three cash flows equals closing cash; the components of return on equity multiply to the whole. Identities are deductive constraints, and the skill checks them first and in code. A failed identity is a finding in its own right — a data error or a real anomaly — and never something to smooth over.

**Empirical regularities.** Some relations are robust findings rather than laws. Earnings with a large accrual component tend to persist less than earnings backed by cash (Sloan, 1996); certain combinations of ratios are associated with earnings manipulation (Beneish, 1999) or with financial distress (Altman, 1968). In the graph such a relation is a rule applied by a defeasible step whose strength reflects how reliable the regularity is in the case at hand, so that the conclusion inherits its uncertainty and can be undercut by circumstances that suspend the regularity.

**Explanations of anomalies.** When a regularity is violated or a ratio moves sharply, several explanations usually compete: an accounting choice, a change in customers' behaviour, a change in the business model, timing. These are hypotheses in one group, updated by evidence with likelihoods. Keeping them apart from the judgment of quality allows an answer to be firm about the *what* and honest about the *why*.

**Decisions.** Choices between investments, loans or projects are taken under risk, where probabilities can be estimated, and often under uncertainty in Knight's (1921) sense, where they cannot. The skill compares options against the user's constraints — horizon, liquidity, risk tolerance, taxes — by expected value and downside, and uses multi-criteria methods when criteria have no common unit: the weighted sum, ordered weighted averaging (Yager, 1988), TOPSIS (Hwang & Yoon, 1981) and its fuzzy extension for linguistic ratings (Chen, 2000). In every case it reports how the ranking changes with the weights, since a ranking that reverses under plausible weights is not a recommendation.

Valuation spans the layers. Discounted cash flow is arithmetic, but its inputs — growth, margins, the discount rate, the terminal value — are assumptions, and the skill records them as assumption nodes, reports the share of value in the terminal value and gives a sensitivity table over the inputs that matter most (Damodaran, 2012).

## 3. Vague thresholds as fuzzy predicates

Financial language is full of vague predicates: high leverage, cheap valuation, weak liquidity, aggressive accounting. The skill replaces each such adjective by a membership function over a named metric with stated benchmarks — for instance, accruals as a fraction of average assets, with membership rising linearly from 0 at 2 % to 1 at 10 % — in the tradition of Zadeh (1965). The gain is that disagreement moves from the adjective to the benchmark, where it can be argued about, and that the effect of the benchmark on the conclusion can be computed.

## 4. Causal claims in market narratives

Explanations of price moves and performance are causal claims and are treated as such: the timing of events relative to the move, control for market, sector and interest-rate movements, and the possibility of reverse causation. Predictive precedence in time series (Granger, 1969) is evidence of association, not of causation. Behavioural traps — overconfidence, anchoring, loss aversion (Kahneman & Tversky, 1979), survivorship bias in track records, the confusion of a good outcome with a good decision — are listed in the skill as standing objections. In economies with high inflation the skill reasons in real terms and asks whether statements are restated under IAS 29.

## 5. A worked case: profits that do not turn into cash

The example uses hypothetical figures. Company X's revenue grew from 100 to 120 and its net income from 10 to 13, while operating cash flow was −2 and then −4 and trade receivables grew from 20 to 32; average total assets were 150.

**Figure 1.** Reasoning graph of the case, rendered from `examples/graphs/financial-reasoning.json`.

<!-- BEGIN GENERATED: mermaid-financial-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Are Company X's earnings of high<br/>quality?"}
    E1[/"<b>E1</b> Revenue 100 → 120 (+20 %); net<br/>income 10 → 13 (+30 %)"/]
    E2[/"<b>E2</b> Operating cash flow −2 and then −4"/]
    E3[/"<b>E3</b> Trade receivables 20 → 32 (+60 %)"/]
    F1["<b>F1</b> Average total assets are 150"]
    D1[\"<b>D1</b> High accruals: μ = 0 at accruals<br/>of 2 % of average assets, rising<br/>linearly to 1 at 10 %"\]
    R1[["<b>R1</b> Profits that persistently fail to<br/>turn into operating cash (high<br/>accruals) signal low earnings<br/>quality"]]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> Days sales outstanding rose from<br/>73 to 97 days<br/><i>v 1.00</i>")
    I2(("Calc · v 1.00"))
    K2("<b>K2</b> Accruals are 17, or 11.3 % of<br/>average assets: fully 'high' under<br/>D1<br/><i>v 1.00</i>")
    I3(("DMP · s 0.90 · v 0.70"))
    C1(["<b>C1</b> Earnings quality is low: reported<br/>profit is not turning into cash,<br/>and the cause is not yet<br/>established<br/><i>v 0.70</i>"])
    X1[/"<b>X1</b> Fast-growing firms naturally build<br/>working capital, so negative cash<br/>flow may be temporary<br/><i>μ 0.50</i>"\]
    F2["<b>F2</b> Receivables grew three times as<br/>fast as revenue (60 % against 20<br/>%)"]
    H1{{"<b>H1</b> Aggressive revenue recognition<br/><i>prior 0.25</i>"}}
    H2{{"<b>H2</b> Customers paying more slowly or<br/>weakening credit quality<br/><i>prior 0.35</i>"}}
    H3{{"<b>H3</b> Deliberately longer payment terms<br/>to win growth<br/><i>prior 0.40</i>"}}
    G1("<b>G1</b> ? Receivables ageing, allowance<br/>for doubtful accounts,<br/>revenue-recognition note and<br/>customer terms would separate H1 …")
    T1[\"<b>T1</b> Request the ageing schedule and<br/>the revenue-recognition note;<br/>compare DSO with peers"/]
    E1 --> I1
    E3 --> I1
    I1 ==> K1
    E1 --> I2
    E2 --> I2
    F1 --> I2
    D1 --> I2
    I2 ==> K2
    K1 --> I3
    K2 --> I3
    R1 --> I3
    I3 ==> C1
    X1 -.->|undercuts| I3
    F2 -.->|attacks 0.70| X1
    K1 -->|for| H1
    K1 -->|for| H2
    K1 -->|for| H3
    K2 -->|for| H1
    K2 -->|for| H2
    K2 -->|for| H3
    H1 -->|possible cause| C1
    G1 -->|would locate the cause| C1
    T1 -->|closes| G1
    C1 -.->|answers| Q1
    classDef question fill:#fffbe6,stroke:#b59f00,color:#1a1a1a
    classDef fact fill:#e8f1fb,stroke:#2f6db5,color:#1a1a1a
    classDef evidence fill:#eaf7ee,stroke:#2e8b57,color:#1a1a1a
    classDef definition fill:#f3ecfa,stroke:#7b4fb0,color:#1a1a1a
    classDef rule fill:#f3ecfa,stroke:#7b4fb0,color:#1a1a1a
    classDef assumption fill:#fff4dc,stroke:#c98a00,color:#1a1a1a
    classDef hypothesis fill:#fdf0e6,stroke:#d2691e,color:#1a1a1a
    classDef claim fill:#f4f4f4,stroke:#555555,color:#1a1a1a
    classDef inference fill:#ffffff,stroke:#333333,color:#1a1a1a
    classDef objection fill:#fdecea,stroke:#c0392b,color:#1a1a1a
    classDef conclusion fill:#e6f4ea,stroke:#1e7e34,color:#1a1a1a,stroke-width:2px
    classDef gap fill:#ffffff,stroke:#999999,color:#1a1a1a,stroke-dasharray:5 5
    classDef entity fill:#eef6f6,stroke:#3a8c8c,color:#1a1a1a
    classDef action fill:#eef0fb,stroke:#3d4db7,color:#1a1a1a
    classDef source fill:#f7f7f2,stroke:#8a8a5c,color:#1a1a1a
    class Q1 question
    class E1,E2,E3 evidence
    class F1,F2 fact
    class D1 definition
    class R1 rule
    class I1,I2,I3 inference
    class K1,K2 claim
    class C1 conclusion
    class X1 objection
    class H1,H2,H3 hypothesis
    class G1 gap
    class T1 action
    linkStyle 12,13 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-financial-reasoning -->

Two computed steps establish the facts that matter. Days sales outstanding rose from 73 to 97 (receivables over revenue times 365), and accruals — net income minus operating cash flow — were 17, or 11.3 % of average assets, which is fully "high" under the stated membership function. The judgment of quality applies the accrual regularity defeasibly with strength 0.9. The strongest defence of the company, that growth naturally ties up working capital (degree 0.5), is answered in part by a fact computed from the same statements: receivables grew three times as fast as revenue. With an attack weight of 0.7 that defence retains 0.30, and the conclusion that earnings quality is low is supported to 0.70.

The cause is a separate question. Three hypotheses — aggressive revenue recognition (prior 0.25), slower-paying customers or weaker credit quality (0.35), and deliberately longer payment terms (0.40) — are updated by the two computed facts with stated likelihoods, giving posteriors of 0.38, 0.29 and 0.33. The evidence leans slightly towards aggressive recognition, because high accruals with negative cash flow are more typical of it, but no hypothesis dominates, and the answer says so. The graph records the documents that would separate them — the receivables ageing, the allowance for doubtful accounts, the revenue-recognition note and customer terms — as a gap linked to the conclusion.

The computed explanations show the structure of the judgment. The attribution spreads the support evenly over the four reported figures (0.18 each), with a small negative share for the growth defence (−0.05) and a small positive share for the fact that answers it (+0.03); the accrual regularity and the membership function are held fixed as background. The counterfactual says that the conclusion would fail only if one of the reported figures were unreliable, which tells the analyst that the first thing to verify is the integrity of the data, not the elegance of the story.

## 6. Discussion

The answer the graph supports is less dramatic than a narrative would be and more useful. It is firm that profit is not converting into cash, explicit about why the obvious defence does not dissolve the concern, and silent about motive where the evidence is silent. A reader who wants to challenge it knows where to push: the benchmark of the membership function, the strength of the regularity, the likelihoods of the hypotheses, or the figures themselves.

## 7. Limitations

The skill provides analysis and education, not investment, tax or legal advice, and it makes no promises about returns. Its conclusions are only as current and as accurate as the data it can obtain and date. Strengths, likelihoods and benchmarks are judgments, made visible but not eliminated. Whether graph-based analyses help investors or analysts decide better is an open empirical question; evaluation on cases with known outcomes (later restatements, defaults) and blind comparison with prose analyses would be natural starting points.

## 8. Conclusion

Typing the premises of a financial argument by their standing — identity, regularity, hypothesis, assumption, decision rule — and computing what can be computed turns a narrative into an argument whose weak points are visible. The explanations then say what the conclusion depends on and what to check next, which is what a careful analyst would want from a colleague.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/financial-reasoning`; worked case in `examples/financial-reasoning.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Altman, E. I. (1968). Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. *The Journal of Finance, 23*(4), 589–609.

Beneish, M. D. (1999). The detection of earnings manipulation. *Financial Analysts Journal, 55*(5), 24–36.

Chen, C.-T. (2000). Extensions of the TOPSIS for group decision-making under fuzzy environment. *Fuzzy Sets and Systems, 114*(1), 1–9.

Damodaran, A. (2012). *Investment Valuation* (3rd ed.). Wiley.

Granger, C. W. J. (1969). Investigating causal relations by econometric models and cross-spectral methods. *Econometrica, 37*(3), 424–438.

Hwang, C.-L., & Yoon, K. (1981). *Multiple Attribute Decision Making: Methods and Applications*. Springer.

International Accounting Standards Board. *IAS 29 Financial Reporting in Hyperinflationary Economies*. IFRS Foundation.

Kahneman, D., & Tversky, A. (1979). Prospect theory: An analysis of decision under risk. *Econometrica, 47*(2), 263–291.

Knight, F. H. (1921). *Risk, Uncertainty and Profit*. Houghton Mifflin.

Sloan, R. G. (1996). Do stock prices fully reflect information in accruals and cash flows about future earnings? *The Accounting Review, 71*(3), 289–315.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Wu, S., Irsoy, O., Lu, S., Dabravolski, V., Dredze, M., Gehrmann, S., Kambadur, P., Rosenberg, D., & Mann, G. (2023). BloombergGPT: A large language model for finance. arXiv:2303.17564.

Yager, R. R. (1988). On ordered weighted averaging aggregation operators in multicriteria decisionmaking. *IEEE Transactions on Systems, Man, and Cybernetics, 18*(1), 183–190.

Zadeh, L. A. (1965). Fuzzy sets. *Information and Control, 8*(3), 338–353.

## How to cite

```bibtex
@techreport{topal2026finance,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Identities, Accruals and Vague Thresholds: A Semantic-Graph Skill for Explainable Financial Reasoning},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-04},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
