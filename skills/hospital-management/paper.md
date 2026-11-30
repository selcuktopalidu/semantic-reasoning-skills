# Queues, Beds and Evidence: An Explainable Skill for Hospital Management Decisions

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-17 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Hospital managers decide about beds, staff, theatre time and patient flow under pressure, usually from averages. Averages mislead in hospitals because waiting is a queueing phenomenon: as occupancy approaches capacity, waits grow far faster than occupancy does, so a small change in length of stay can matter as much as a large investment in beds. This report presents an open Agent Skill that frames hospital management decisions as semantic reasoning graphs. Demand and capacity are computed with Little's law and the Erlang C formula, and the model's assumptions are drawn as explicit nodes. Options are compared on the same model. Rules of good practice, such as trying the cheaper and reversible option first and pairing every target with a measure of harm, enter as defeasible rules with stated strengths. Patient-safety concerns are objections that evidence or monitoring must answer, and changes are evaluated as interrupted time series. In the worked case, a forty-bed ward at 90 % occupancy can cut the mean wait for a bed from eleven hours to under two either by adding four beds or by shortening stays by half a day, and the graph explains why the second should be tried first.

**Keywords:** hospital management; patient flow; bed capacity; queueing theory; Erlang C; patient safety; interrupted time series; explainable AI; large language models

---

## 1. Introduction

A ward with 90 % of its beds occupied on average looks as if it has room to spare. It does not. Emergency admissions arrive unevenly and patients leave unevenly, so on many days the ward is full, and patients wait in the emergency department or are placed on the wrong ward. Managers who reason from the average are surprised; managers who reason from the queue are not. Litvak and Fineberg (2013) made the same point for hospitals generally: much of the crowding that looks like a shortage of capacity is produced by variability, some of it self-inflicted through the scheduling of elective admissions.

Language-model assistants asked about such problems tend to produce lists of generic measures (more staff, better discharge planning, more beds) without the arithmetic that would rank them. The skill described here puts the arithmetic first. It treats a ward as a queue, computes what each option does to waits, states the assumptions under which the computation holds, and only then applies the judgements that a decision requires. It uses the graph format and checker of the framework (Topal, 2026a) and a shared file of management methods common to the management skills in the collection.

## 2. Wards as queues

Three results do most of the work. Little's law states that, in a stable system, the average number present equals the arrival rate times the average time spent (Little, 1961). For a ward, the mean number of occupied beds, the offered load *a*, is the admission rate times the mean length of stay, and occupancy is *a* divided by the number of beds *c*. The Erlang C formula then gives, for a system with *c* servers, random arrivals and exponentially distributed service times, the probability that an arrival must wait and the mean wait. For a bed-based system the servers are the beds and the service time is the stay. Kingman's heavy-traffic approximation explains the shape of the result: the mean wait grows in proportion to ρ/(1 − ρ), where ρ is the utilisation, multiplied by a factor for the variability of arrivals and service (Kingman, 1961). As ρ approaches 1, the wait does not rise gently; it explodes.

These are approximations, and the skill says so in the graph. Real arrivals follow daily and weekly cycles, stays are skewed, and patients are transferred between wards. Green (2006) surveys how queueing models are applied in health care and where they need adjustment for such effects. Simulation can handle what the formulas cannot. A stochastic simulation of bed use found that the risk of bed crises rises sharply once average occupancy exceeds about 85 % (Bagust, Place & Posnett, 1999), a figure that agrees with the queueing results and is widely cited in planning. The skill uses the closed-form model to compare options quickly and transparently, and it records the data that would allow the comparison to be checked by simulation as a gap in the graph.

One structural consequence deserves emphasis. Pooling capacity reduces waits: two wards of twenty beds serving separate streams make patients wait longer than one ward of forty beds serving both, at the same occupancy. The skill therefore asks, before adding beds, whether existing beds are divided into pools that need not be separate.

## 3. Quality, safety and the people who staff the beds

A bed is not capacity without the staff to care for the patient in it. In a large study of surgical patients, each additional patient per nurse was associated with a 7 % increase in the odds of death within thirty days of admission (Aiken et al., 2002). An option that adds beds without adding nurses therefore trades waiting for risk, and the skill requires the staffing that each option needs to be stated beside it.

Donabedian's distinction between structure, process and outcome (Donabedian, 1988) organises the measures the skill uses. Reason's account of accidents as the alignment of holes in several layers of defence (Reason, 2000) organises its treatment of safety: a change to flow is examined for the defences it weakens. Process changes can have large effects on outcomes. When a surgical safety checklist was introduced in eight hospitals in eight countries, the death rate fell from 1.5 % to 0.8 % and the rate of inpatient complications from 11.0 % to 7.0 % (Haynes et al., 2009).

Measures also change behaviour. A target for length of stay invites discharges that are premature; a target for emergency-department waits invites patients being moved to wherever the clock stops. Campbell (1979) warned that the more a quantitative indicator is used for decisions, the more it is subject to corruption pressures. The skill responds in the way the balanced scorecard tradition suggests (Kaplan & Norton, 1992), by pairing every target with a counter-metric that would reveal gaming or harm, readmissions for length of stay being the standard example.

## 4. Evaluating a change

Hospitals usually change one ward at a time and cannot randomise. The skill's default design is the interrupted time series: a run of weekly or monthly observations before and after the change, analysed with segmented regression for changes in level and trend, with seasonality and autocorrelation taken into account (Bernal, Cummins & Gasparrini, 2017; Shadish, Cook & Campbell, 2002). Where several wards will adopt a change in turn, a stepped-wedge design is better; where a comparable ward does not change, a difference-in-differences comparison adds a control. The skill warns against one common trap: wards are often chosen for improvement when their figures are at their worst, and regression to the mean will then produce an apparent improvement whatever is done.

## 5. A worked case

Ward 7 of a hypothetical hospital has forty beds, admits eight emergency patients a day and keeps them for 4.5 days on average. Emergency patients wait too long for a bed. Option A adds four beds, which requires about five nursing posts and capital. Option B reduces the mean stay to 4.0 days by discharging before noon and at weekends, without changing clinical criteria for discharge. Table 1 shows what the model predicts.

**Table 1.** Waits for a bed under the M/M/c model (offered load = admissions per day × mean stay in days).

| | beds | offered load | occupancy | P(wait) | mean wait, all patients | mean wait, those who wait |
|---|---|---|---|---|---|---|
| now | 40 | 36 | 90.0 % | 0.412 | 11.1 h | 27.0 h |
| option A | 44 | 36 | 81.8 % | 0.139 | 1.9 h | 13.5 h |
| option B | 40 | 32 | 80.0 % | 0.121 | 1.5 h | 12.0 h |

The present position is bad: two emergency patients in five wait for a bed, and those who wait spend more than a day doing so. Both options cut the mean wait to under two hours. They differ in cost and reversibility. Option A requires capital and five posts that may take months to fill; option B requires a change in when patients leave, which can be reversed quickly if it goes wrong. The graph therefore applies a rule of good practice, that when options have similar effects the cheaper and reversible one should be tried first with a measure of harm, as a default of strength 0.9. The obvious risk of option B, premature discharge leading to readmission, is an objection held at truth 0.4. It is answered in part by the design of the option, which moves discharge times without changing clinical criteria, and by weekly monitoring of thirty-day readmissions with a stop rule. Box 1 reproduces the checker's explanation of the recommendation.

**Box 1.** Attribution, contrast and counterfactual for the recommendation, generated from `examples/graphs/hospital-management.json`.

<!-- BEGIN GENERATED: xai-hospital-management -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.70, against 0.00 with no premise established; Shapley values):
  - F1 +0.18 — Ward 7 (hypothetical): 40 beds, 8 emergency admissions a day, mean length of stay 4.5 days (12 months to Oct 2026)
  - A1 +0.18 — M/M/c model: Poisson arrivals, exponential stays, beds as servers, no transfers out
  - F2 +0.18 — Option A: four more beds, needing about five more nursing posts and capital
  - F3 +0.18 — Option B: mean stay of 4.0 days by discharging before noon and at weekends, with clinical criteria unchanged
  - X1 -0.04 — Shorter stays may send patients home too early and raise readmissions
  - E2 +0.02 — Option B moves discharge times and weekend discharges, not clinical criteria; readmissions are tracked weekly with a stop rule

**Why this conclusion and not the alternative (contrast).**
- C1 (0.70) rather than objection X1 (0.30) against C1: it is answered by E2.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if A1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F3 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-hospital-management -->

The attribution shows that the recommendation rests equally on the four inputs of the comparison: the ward's figures, the model and the two options. The readmission objection takes a small share away, and the evidence answering it gives a little back. The contrast explains why the recommendation is preferred to the objection, and the counterfactual says that each input would have to lose half its credibility before the recommendation fell.

## 6. Discussion

The main contribution is to make a familiar argument checkable. Experienced bed managers know that a ward at 90 % is in trouble and that discharge timing matters; the graph shows how much, under which assumptions, and what would change the conclusion. The model assumption is not hidden in the arithmetic but drawn as a node with its own gap, so a reader who doubts it knows what data would settle the matter: the hourly arrival profile and the actual distribution of stays, which a simulation would use.

The second contribution is that safety and gaming are part of the argument from the start. In many management analyses they appear as caveats after the recommendation. Here they are objections that the recommendation must answer, and the strength of the answer limits the strength of the conclusion. A recommendation that ignored readmissions would be flagged by the checker as resting on an unanswered objection.

The approach also clarifies when beds are the right answer. If option B were tried and failed to reduce waits, or if readmissions rose and the stop rule fired, the graph would lose its support for B and the comparison would favour A. The pilot is therefore designed as a test that can change the decision, not as a formality.

## 7. Limitations

The queueing results rest on simplifying assumptions; they are adequate for comparing options and weaker as forecasts of absolute waits. The figures in the worked case are hypothetical. Costs are described qualitatively; a full appraisal would cost the options, including the cost of waiting itself. The skill does not make clinical decisions, and changes to discharge practice need clinical governance of their own. Patient-level data are health data under data-protection law (in Turkey, KVKK; in the European Union, the GDPR), and analyses should use aggregated or properly protected data. The skill has not been evaluated empirically. Natural evaluations would compare its predictions with observed waits after real capacity changes, and would ask whether managers given the graph choose differently, or more consistently, than managers given a conventional briefing.

## 8. Conclusion

Hospital capacity is a queueing problem with a safety constraint. A skill that computes the queue, states its assumptions, compares options on the same footing and makes harm an explicit objection lets managers see why a cheaper change can be the better first move, and what would prove it wrong.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/hospital-management`; worked case in `examples/hospital-management.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Aiken, L. H., Clarke, S. P., Sloane, D. M., Sochalski, J., & Silber, J. H. (2002). Hospital nurse staffing and patient mortality, nurse burnout, and job dissatisfaction. *JAMA, 288*(16), 1987–1993.

Bagust, A., Place, M., & Posnett, J. W. (1999). Dynamics of bed use in accommodating emergency admissions: Stochastic simulation model. *BMJ, 319*(7203), 155–158.

Bernal, J. L., Cummins, S., & Gasparrini, A. (2017). Interrupted time series regression for the evaluation of public health interventions: A tutorial. *International Journal of Epidemiology, 46*(1), 348–355.

Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning, 2*(1), 67–90.

Donabedian, A. (1988). The quality of care: How can it be assessed? *JAMA, 260*(12), 1743–1748.

Green, L. V. (2006). Queueing analysis in healthcare. In R. W. Hall (Ed.), *Patient Flow: Reducing Delay in Healthcare Delivery* (pp. 281–307). Springer.

Haynes, A. B., Weiser, T. G., Berry, W. R., Lipsitz, S. R., Breizat, A.-H. S., Dellinger, E. P., et al. (2009). A surgical safety checklist to reduce morbidity and mortality in a global population. *New England Journal of Medicine, 360*(5), 491–499.

Kaplan, R. S., & Norton, D. P. (1992). The balanced scorecard: Measures that drive performance. *Harvard Business Review, 70*(1), 71–79.

Kingman, J. F. C. (1961). The single server queue in heavy traffic. *Mathematical Proceedings of the Cambridge Philosophical Society, 57*(4), 902–904.

Little, J. D. C. (1961). A proof for the queuing formula L = λW. *Operations Research, 9*(3), 383–387.

Litvak, E., & Fineberg, H. V. (2013). Smoothing the way to high quality, safety, and efficiency. *New England Journal of Medicine, 369*(17), 1581–1583.

Reason, J. (2000). Human error: Models and management. *BMJ, 320*(7237), 768–770.

Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and Quasi-Experimental Designs for Generalized Causal Inference*. Houghton Mifflin.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

## How to cite

```bibtex
@techreport{topal2026hospital,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Queues, Beds and Evidence: An Explainable Skill for Hospital Management Decisions},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-17},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
