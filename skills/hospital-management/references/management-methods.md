# Management methods

Shared by the management skills (hospital, university, startup, bank personnel, SWOT and persona analysis). Each skill adds its own domain file; this one holds the methods they have in common.

## Contents
1. Frame the decision
2. Stakeholders and constraints
3. Evidence for management claims
4. Measures, targets and gaming
5. Did the change work? Causal evaluation of interventions
6. Queues and capacity
7. Experiments, cohorts and small samples
8. Choosing among options
9. Risk registers and graded judgements
10. Decisions about people: law, data protection and fairness
11. Graph pattern

## 1. Frame the decision

Name the decision owner, the decision itself and its deadline. List the options, always including "do nothing" and "wait for better information". Separate objectives (what success means, fixed before results are seen) from constraints (budget, law, capacity, ethics). Note whether the decision can be reversed cheaply; a reversible decision can be taken on thinner evidence and revisited, while an irreversible one deserves more analysis and a staged commitment.

## 2. Stakeholders and constraints

List who is affected and what each wants: patients or customers, staff, managers, owners or funders, regulators, the public. Rank them by interest and by power to block or enable (Freeman 1984 frames management around stakeholders). Conflicting interests become `objection` nodes that the recommendation must answer or explicitly accept.

## 3. Evidence for management claims

Evidence-based management asks for the best available evidence, judged critically (Rousseau 2006; Pfeffer & Sutton 2006). In rough order of strength for questions of cause:

1. randomised trials or pilots of the intervention itself;
2. quasi-experiments with a comparison group (§5);
3. the organisation's own data, with stated definitions, denominators and dates;
4. benchmarks from comparable organisations, with their definitions checked;
5. published studies of other settings, weighed for transferability;
6. expert judgement and stakeholder testimony;
7. anecdotes, which can raise a question but cannot settle it.

Before using any figure, check its definition, numerator and denominator, the period, missing data, and whether only survivors were counted. A benchmark that defines a measure differently is not a comparison.

## 4. Measures, targets and gaming

A measure needs a definition: numerator, denominator, period, source and owner. Leading indicators move before outcomes; lagging indicators confirm them. When a measure becomes a target it tends to stop measuring what it did (Goodhart's law, in Strathern's 1997 formulation), and the more a quantitative indicator is used for social decisions, the more it is corrupted (Campbell 1979). Expect gaming: cream-skimming of easy cases, splitting work to raise counts, shifting activity across reporting periods, and behaviour aimed at thresholds. Pair every target with a counter-measure that would reveal gaming (sales with complaints and early cancellations, length of stay with readmissions, publication counts with field-normalised impact), and balance financial measures with customer, process and learning measures (Kaplan & Norton 1992).

## 5. Did the change work? Causal evaluation of interventions

A before-and-after comparison is weak evidence: seasonality, secular trends and regression to the mean (units chosen because they did badly tend to improve anyway) mimic effects. Prefer:

- **difference-in-differences**: the change in the treated unit minus the change in a comparable untreated unit, valid if their trends would have been parallel;
- **interrupted time series**: many observations before and after, modelling level and slope changes;
- **randomised or stepped-wedge rollouts**, where units start the intervention in random order.

Check for confounding (what else changed?), selection (who chose to take part?) and Simpson's paradox (an effect in every subgroup can reverse in the aggregate when the subgroups differ in size). Shadish, Cook and Campbell (2002) and Angrist and Pischke (2009) are the standard references. In the graph, draw the assumed mechanism with `causes` edges and the observed association with `correlates`, so that the checker can flag confounders.

## 6. Queues and capacity

Wherever demand arrives and waits for a limited resource (beds, clinics, tellers, support staff), use queueing arithmetic and do it in code.

- **Little's law**: L = λW. The average number in a system equals the arrival rate times the average time spent in it (Little 1961). A ward's average occupied beds equal admissions per day times the average length of stay.
- **Utilisation**: ρ = λ / (cμ) for c servers each serving at rate μ. Waiting grows without bound as ρ approaches 1, and it grows steeply well before that.
- **Erlang C** (M/M/c): with offered load a = λ/μ, the probability that an arrival must wait is
  C(c, a) = [aᶜ/c! · c/(c − a)] / [Σₖ₌₀^{c−1} aᵏ/k! + aᶜ/c! · c/(c − a)],
  and the mean wait is W_q = C(c, a) / (cμ − λ).
- **Variability**: for a single server, Kingman's approximation W_q ≈ ρ/(1 − ρ) · (c_a² + c_s²)/2 · τ shows that waiting scales with the variability of arrivals and of service as well as with utilisation (Kingman 1961). Smoothing arrivals reduces waits without adding capacity.
- **Pooling**: one shared queue for several servers waits less than separate queues with the same total capacity.
- Peaks matter more than averages: compute hour by hour or day by day when demand varies.

State the model's assumptions (Poisson arrivals, exponential service, no blocking or abandonment) as an `assumption` node, and validate against observed waits or a simulation.

## 7. Experiments, cohorts and small samples

Fix the metric, the sample size and the stopping rule before an experiment starts; checking results repeatedly and stopping at the first good moment inflates false positives. For conversion rates, a Beta–binomial model gives a posterior that small samples cannot make look certain. Analyse retention by cohort (customers or students who started in the same period) rather than in aggregate, where new arrivals hide the decay of older cohorts. Report uncertainty with every estimate.

## 8. Choosing among options

- **Expected value and decision trees** for uncertain outcomes, with the value of information: how much a study or pilot would be worth before committing.
- **Multi-criteria decision making**: weighted sums when criteria are on comparable scales; the analytic hierarchy process for eliciting weights by pairwise comparison, with a consistency ratio below about 0.10 (Saaty 1980); TOPSIS and fuzzy TOPSIS for ranking under vague ratings (`references/fuzzy-logic.md`).
- **Sensitivity**: report how far each weight can move before the ranking changes. A recommendation that flips under a small change of weights is a close call and should be presented as one.
- **Staging**: where commitment is costly, buy information first with a pilot, a reversible step or an option to expand.

## 9. Risk registers and graded judgements

Describe each risk by cause, event and consequence, with an owner. Grade likelihood and impact with stated scales or fuzzy terms (unlikely, possible, likely; minor, moderate, major) and combine them with an explicit rule base rather than by multiplying ordinal labels. Record controls as preventive or detective, the residual risk after controls, and key risk indicators that warn early.

## 10. Decisions about people: law, data protection and fairness

- **Labour law and collective agreements** of the jurisdiction set what can be decided and how (in Turkey, for example, the Labour Law No. 4857; in the EU, national law implementing the directives). Check them before recommending changes to pay, hours or dismissals.
- **Data protection**: a lawful basis, purpose limitation and data minimisation (EU GDPR; Turkey's Law No. 6698 on the Protection of Personal Data, KVKK). Health data, union membership and similar categories need special care; solely automated decisions with significant effects on people are restricted (GDPR Art. 22).
- **Fairness**: compare like with like before concluding that a group is treated differently, and check for Simpson's paradox. A common screen for adverse impact is a selection rate for a group below four fifths of the highest group's rate (US Uniform Guidelines, 29 CFR 1607.4(D)); it is a screen, not proof. The EU Pay Transparency Directive (2023/970) adds pay reporting and joint pay assessments where an unexplained gender pay gap of at least 5% persists; check its national transposition.
- In examples and reports, describe people in aggregate; never expose an identifiable individual.

## 11. Graph pattern

The decision is the `question`; options are `hypothesis` nodes in one group or `claim` nodes; criteria and rules of thumb are `rule` or `definition` nodes, graded where they are vague; dated data are `fact` or `evidence` nodes with their sources; calculations are `deduction.computation` steps with the formula in `formal`; mechanisms are `causes` edges; stakeholder concerns are `objection` nodes; unknowns that would change the choice are `gap` nodes; the recommendation is a `conclusion` with its confidence and the condition that would reverse it; next steps are `action` nodes with an owner and a date.

## References

Angrist, J. D., & Pischke, J.-S. (2009). *Mostly Harmless Econometrics*. Princeton University Press. · Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning, 2*(1), 67–90. · Freeman, R. E. (1984). *Strategic Management: A Stakeholder Approach*. Pitman. · Kaplan, R. S., & Norton, D. P. (1992). The balanced scorecard: Measures that drive performance. *Harvard Business Review, 70*(1), 71–79. · Kingman, J. F. C. (1961). The single server queue in heavy traffic. *Mathematical Proceedings of the Cambridge Philosophical Society, 57*(4), 902–904. · Little, J. D. C. (1961). A proof for the queuing formula L = λW. *Operations Research, 9*(3), 383–387. · Pfeffer, J., & Sutton, R. I. (2006). Evidence-based management. *Harvard Business Review, 84*(1), 62–74. · Rousseau, D. M. (2006). Is there such a thing as "evidence-based management"? *Academy of Management Review, 31*(2), 256–269. · Saaty, T. L. (1980). *The Analytic Hierarchy Process*. McGraw-Hill. · Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and Quasi-Experimental Designs for Generalized Causal Inference*. Houghton Mifflin. · Strathern, M. (1997). "Improving ratings": Audit in the British university system. *European Review, 5*(3), 305–321.
