# Runway, Retention and the Pivot Decision: An Explainable Skill for Startup Management

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-19 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Start-ups make their largest decisions on the thinnest evidence: which customers to serve, whether to change direction, when to raise money and how much to spend while waiting. The arithmetic behind these decisions is short, but it is often skipped or done in aggregate, where a healthy segment hides a loss-making one. This report presents an open Agent Skill for start-up management that computes runway, unit economics and payback by segment in explicit steps; treats rules of thumb, such as a lifetime-value-to-acquisition-cost ratio of about three, as defeasible rules; answers doubts about small samples with sensitivity calculations rather than reassurance; and keeps two questions apart that founders often merge, whether a customer is worth acquiring and whether the company can afford to wait for that customer to pay back. In the worked case, a software company with twelve months of cash finds that only its mid-market segment creates value, that the conclusion survives a doubling of the uncertain churn rate, and that focusing on that segment makes the cash position worse before it makes it better.

**Keywords:** start-up management; unit economics; customer lifetime value; runway; cohort retention; lean start-up; entrepreneurial experimentation; explainable AI; large language models

---

## 1. Introduction

Founders are told to focus, to experiment, to pivot when the evidence says so and to persevere when it does not. The advice is sound and hard to apply, because the evidence is thin and the decisions interact. A segment can be attractive per customer and ruinous for cash. A churn rate can look healthy over nine months and collapse at the first annual renewal. A pivot can be the right decision taken with too little runway left to test it.

Language-model assistants asked to advise on such decisions tend to reproduce the advice without the arithmetic. The skill described here reverses the order. It computes the quantities a decision depends on, by segment and with the sample behind each figure, and lets the judgements follow from them in a semantic reasoning graph (Topal, 2026a). Where the company's accounts are in question, the financial-reasoning skill of the same collection checks them (Topal, 2026b); this skill takes the figures as given and asks what they imply for the decision.

## 2. The arithmetic a founder cannot skip

Runway is cash divided by net monthly burn. It answers the most urgent question a start-up faces, how long it can continue on its present course, and it should be compared with the time needed to reach the next milestone and to raise money, which usually takes months.

Unit economics answer whether growth creates value. For a subscription business, the monthly gross margin per account is the average revenue per account times the gross margin. With a constant monthly churn rate *c*, the expected lifetime of an account is 1/*c* months and its lifetime value is the monthly gross margin divided by *c*. The customer acquisition cost is all sales and marketing spending divided by new customers. Two ratios then matter. Lifetime value divided by acquisition cost says whether a customer is worth acquiring at all. Acquisition cost divided by monthly gross margin, the payback period, says how long the company waits to get its money back. Practitioners often treat an LTV-to-CAC ratio of about three as healthy, but that is a benchmark, not a law, and the skill represents it as a defeasible rule.

Constant churn is a simplification with known biases. When customers differ, those most likely to leave do so first, so the churn rate of a cohort tends to fall over time and an early estimate understates the value of the customers who stay (Fader & Hardie, 2007). Annual contracts work the other way, hiding churn until the first renewal. Gupta et al. (2006) review the richer models available. The skill does not choose among them by default. It states the churn estimate with its sample and period and tests the decision against a pessimistic alternative.

## 3. Learning under uncertainty

The lean start-up literature treats a business plan as a set of hypotheses to be tested cheaply and in order of risk (Ries, 2011; Blank, 2013). Kerr, Nanda and Rhodes-Kropf (2014) describe entrepreneurship as experimentation whose cost determines which ideas are worth trying. The approach has experimental support: in a randomised trial with early-stage founders, those trained to formulate and test hypotheses pivoted more often and earned more revenue than a control group (Camuffo et al., 2020).

The skill applies this in two ways. Each experiment is planned with its metric, the threshold that would change the decision and the sample it needs before it is run. And each decision is stated with the evidence that would reverse it, so that persevering and pivoting are both answerable to data. Retention curves by monthly cohort are the main evidence. Curves that flatten above zero suggest that some customers have found lasting value; curves that decline towards zero suggest the product has not, whatever the top-line growth.

## 4. A worked case

A hypothetical software company has $1.2 million in cash and a net burn of $100,000 a month. It sells to small businesses, 410 customers over the last year, and to mid-market firms, 24 customers over nine months. Table 1 gives the unit economics by segment.

**Table 1.** Unit economics by segment, with the mid-market churn rate doubled as a sensitivity test.

| | small businesses | mid-market | mid-market, churn doubled |
|---|---|---|---|
| revenue per account, monthly | $100 | $600 | $600 |
| gross margin | 80 % | 80 % | 80 % |
| churn, monthly | 6 % | 1.5 % | 3 % |
| acquisition cost | $1,200 | $9,000 | $9,000 |
| lifetime value | $1,333 | $32,000 | $16,000 |
| LTV ÷ CAC | 1.11 | 3.56 | 1.78 |
| payback | 15 months | 18.75 months | 18.75 months |

A small-business customer returns barely more than it costs to acquire, which leaves nothing for product, support or overheads. A mid-market customer returns three and a half times its cost. The graph applies the rule of thumb as a default of strength 0.9 and concludes that the company should focus acquisition on the mid-market and stop paying to acquire small businesses.

The obvious objection is that the mid-market figure rests on 24 customers observed for nine months. The graph holds that objection at truth 0.6 and answers it with a computation rather than an assurance: at twice the churn, the mid-market ratio is still 1.78, well above the small-business figure. The answer attacks the objection with weight 0.7, leaving 0.3 of its force, which is the honest residue of a small sample that could hide churn worse than double.

The second conclusion concerns cash. Runway is twelve months, and a mid-market customer takes 18.75 months to pay back its acquisition cost. Each new mid-market customer therefore improves the business and weakens the bank balance for a year and a half. The graph applies the rule that a company should raise money or cut costs well before the runway ends and concludes that focus alone does not fix the cash position: the burn should be cut to about $70,000 a month, which extends the runway to about seventeen months, and bridge-financing talks should begin now. Table 2 reproduces the checker's verdict on both conclusions.

**Table 2.** Support and grounded status of the two conclusions, generated from `examples/graphs/startup-management.json`.

<!-- BEGIN GENERATED: check-startup-management -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Focus acquisition on mid-market customers and stop paid acquisition of small businesses | 0.70 | IN |
| C2: Focus alone does not fix cash: cut burn to about $70k a month (runway about 17 months) and open bridge-financing talks now | 0.85 | IN |
<!-- END GENERATED: check-startup-management -->

The cash conclusion is better supported than the focus conclusion because it does not depend on the uncertain churn rate. It follows from the runway and the payback period, both computed from figures the company knows well.

## 5. Discussion

The worked case illustrates the skill's central habit: separating questions that founders often merge. Whether a customer is worth acquiring is a question about value; whether the company can afford to acquire that customer now is a question about timing. The same segment can answer yes to the first and no to the second. A summary that said only "focus on the mid-market" would have been right and dangerous.

It also illustrates how the skill treats uncertainty. Small samples are normal in start-ups, and refusing to decide until samples are large is itself a decision, usually a bad one. The skill's answer is to ask whether the decision survives a pessimistic but plausible change in the uncertain input. When it does, as here, the decision can be taken with the uncertainty stated. When it does not, the graph points to the experiment or the cohort data that would settle it, and the runway says whether there is time to run it.

Finally, the graph gives the decision a review date. The action attached to the focus conclusion is to re-estimate churn and acquisition cost each month and to revisit the decision after three more cohorts. That turns the decision into a hypothesis, which is what the lean start-up literature asks for, without leaving it open indefinitely.

## 6. Limitations

The figures in the worked case are hypothetical, and the formulas are the simplest standard ones; businesses with expansion revenue, usage-based pricing or annual contracts need richer models. The skill does not value companies or advise on investment, and it treats financing terms only in outline. Rules of thumb carry the authority of practice, not of evidence, and the skill marks them as such. The skill has not been evaluated empirically. Natural evaluations would compare its recommendations with what happened to companies facing similar figures, and would test whether founders given the graph distinguish value from timing more reliably than founders given a conventional analysis.

## 7. Conclusion

Start-up decisions depend on a handful of quantities that can be computed in minutes. A skill that computes them by segment, tests them against their weakest input and keeps value apart from timing gives founders an argument they can check, and a date on which to check it again.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/startup-management`; worked case in `examples/startup-management.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Blank, S. (2013). Why the lean start-up changes everything. *Harvard Business Review, 91*(5), 63–72.

Camuffo, A., Cordova, A., Gambardella, A., & Spina, C. (2020). A scientific approach to entrepreneurial decision making: Evidence from a randomized control trial. *Management Science, 66*(2), 564–586.

Fader, P. S., & Hardie, B. G. S. (2007). How to project customer retention. *Journal of Interactive Marketing, 21*(1), 76–90.

Gupta, S., Hanssens, D., Hardie, B., Kahn, W., Kumar, V., Lin, N., Ravishanker, N., & Sriram, S. (2006). Modeling customer lifetime value. *Journal of Service Research, 9*(2), 139–155.

Kerr, W. R., Nanda, R., & Rhodes-Kropf, M. (2014). Entrepreneurship as experimentation. *Journal of Economic Perspectives, 28*(3), 25–48.

Ries, E. (2011). *The Lean Startup*. Crown Business.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Topal, S. (2026b). *Identities, Accruals and Vague Thresholds: A Semantic-Graph Skill for Explainable Financial Reasoning* (Technical Report SRS-2026-04). İzmir Demokrasi University.

## How to cite

```bibtex
@techreport{topal2026startup,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Runway, Retention and the Pivot Decision: An Explainable Skill for Startup Management},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-19},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
