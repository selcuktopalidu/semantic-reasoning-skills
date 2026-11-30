# Incentives, Conduct and Fairness: An Explainable Skill for Bank Personnel Management

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-20 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

In a bank, decisions about staff are also decisions about customers' money. How branch staff are paid shapes what they sell, how many people work in a contact centre shapes how long customers wait, and how promotions are decided shapes who is trusted with risk. Supervisors have written detailed rules for some of these decisions because the consequences of getting them wrong have been severe. This report presents an open Agent Skill for bank personnel management that builds such decisions as semantic reasoning graphs with two layers: an argument layer that tests a plan against supervisory rules, evidence and stated thresholds, and a causal layer that draws how an incentive is supposed to work and how it can be gamed. Precedents enter by analogy, with relevant differences as undercutters. Management's defences become objections that must be answered with evidence about design and controls. Vague judgements such as "heavy reliance on variable pay" are graded against membership functions stated in advance. In the worked case, a per-product sales bonus worth up to 60 % of base pay, with no qualitative criteria and no clawback, is found to fall short of the European Banking Authority's guidelines and to share the design that produced the Wells Fargo accounts scandal.

**Keywords:** bank management; remuneration; sales incentives; conduct risk; mis-selling; pay transparency; fairness; argumentation; explainable AI; large language models

---

## 1. Introduction

Banks manage people under three sets of pressure at once. Commercial targets ask for more sales and lower costs. Supervisors ask that remuneration should not reward taking risks with the bank's balance sheet or with customers' interests. Labour and data-protection law constrain how staff are hired, monitored, paid and dismissed. Decisions that satisfy one pressure often violate another, and the violations tend to surface years later, as complaints, fines or scandals.

The skill described here is built for the decisions where these pressures meet: incentive and remuneration design, workforce planning for branches and contact centres, performance management and promotion, and the controls that make misconduct harder. It follows the collection's general method (Topal, 2026a): facts and rules are separate nodes, every step states its method and warrant, uncertain steps carry a strength, and objections must be answered. What is specific to banking is the regulatory structure, which supplies unusually precise rules, and the causal structure of incentives, which the skill draws explicitly.

## 2. Why incentives misfire

The management literature has long warned that organisations reward one thing while hoping for another (Kerr, 1975). Agency theory explains why the problem is sharpest when a job has several tasks of which only some are easy to measure. Holmström and Milgrom (1991) showed that strong incentives on measurable tasks draw effort away from unmeasured ones, so that when the unmeasured task matters, weak incentives can be optimal. A branch adviser's job is a clear case: sales are easy to count, while the suitability of each sale for the customer is not. Incentives can also crowd out the motives that made people do the unmeasured task well in the first place (Gneezy, Meier & Rey-Biel, 2011).

Evidence from financial services confirms the pattern. In a study of misconduct among financial advisers in the United States, Egan, Matvos and Seru (2019) found that misconduct was concentrated among advisers with previous records, who were substantially more likely to reoffend, and that some firms persistently employed them. The most cited case is Wells Fargo. In September 2016 the US Consumer Financial Protection Bureau fined the bank $100 million after employees, spurred by sales targets and incentive pay, opened deposit and credit-card accounts that customers had not authorised; by the bank's own analysis more than two million accounts may have been opened this way. The Bureau's director made two points that the skill takes as a guide: incentive pay is common and can motivate good behaviour, but incentive programmes that are not monitored carefully carry serious risks (CFPB, 2016).

## 3. The rules

Supervisory rules turn these lessons into requirements, and the skill represents each as a rule node against which the features of a plan are tested. Table 1 lists the main rules the skill applies and how each enters the graph.

**Table 1.** Rules on pay and people in banking, and their form in the graph.

| rule | what it requires | in the graph |
|---|---|---|
| EBA Guidelines on remuneration of sales staff (EBA/GL/2016/06) | pay that does not create incentives to favour the seller's or the bank's interests to the detriment of consumers; qualitative criteria such as fair treatment of consumers; monitoring of outcomes | rule; the plan's features are tested by subsumption |
| Capital Requirements Directive, Art. 94 (Directive 2013/36/EU) | for staff who materially affect the bank's risk profile, variable pay capped at 100 % of fixed pay (200 % with shareholder approval), deferral, payment partly in instruments, malus and clawback | rule; the ratio is a computation |
| EBA Guidelines on sound remuneration policies (EBA/GL/2021/04) | how institutions identify risk takers and apply the remuneration requirements in proportion to their size and risk | rule; proportionality as a stated threshold |
| Pay Transparency Directive (EU) 2023/970 | reporting of gender pay gaps by larger employers, including in variable pay, and a joint pay assessment where an unexplained gap of at least 5 % is not remedied | computation on pay data; fairness test |
| Uniform Guidelines on Employee Selection Procedures, 29 CFR § 1607.4(D) | a selection rate for any group below four-fifths of the highest group's rate is generally regarded as evidence of adverse impact | computation; an indicator, not proof |
| Whistleblower Protection Directive (EU) 2019/1937 | protected internal and external reporting channels, and protection against retaliation | control; its absence is a gap |
| labour and data-protection law (in Turkey, Labour Law No. 4857 and the Personal Data Protection Law No. 6698) | lawful grounds and procedure for changes to pay and for dismissal; a lawful basis and proportionality for monitoring staff | rule; constraints on remedies |

Two features of this table matter for the method. First, the rules differ in kind. Some are bright lines, such as the bonus cap; some are standards that need judgement, such as the requirement that pay not favour the bank's interests to the detriment of consumers; some are statistical tests that indicate a problem without proving one, such as the four-fifths rule. The skill marks the difference by using deduction for bright lines, graded predicates for standards and evidence nodes for statistical indicators. Second, the rules apply to different populations. The bonus cap applies to identified risk takers, while the guidelines on sales staff apply to the people who deal with consumers. The skill requires the population to be named before any rule is applied.

## 4. Two layers: argument and mechanism

A plan's features are facts quoted from the plan. The rules are applied to them by subsumption. Where a judgement is vague, the skill defines it before using it: "heavy reliance on sales pay", for instance, can be given a membership of 0 when the sales bonus can reach at most 10 % of base pay, rising linearly to 1 at 50 %. Precedents such as Wells Fargo enter through analogy steps whose strength reflects how close the cases are, and relevant differences undercut the analogy rather than being ignored.

Beside this argument layer, the skill draws the mechanism the argument talks about as a small causal graph. The bonus raises the pressure to sell; pressure raises both sales and unsuitable or unauthorised sales; monitoring and qualitative criteria push unsuitable sales down. The causal layer does not change the argument's values. It makes the gaming path visible, and the checker reads it for structural warnings. In the worked case it reports that unsuitable sales are a collider of sales pressure and monitoring, a reminder that analysing only the branches with mis-selling complaints would distort how pressure and monitoring appear to be related.

## 5. A worked case

A hypothetical retail bank proposes to pay branch staff a bonus for each card, overdraft and insurance policy they sell, up to 60 % of base pay, against monthly branch targets. The plan has no qualitative criteria, no deferral and no malus or clawback. The skill finds that the plan rewards volume regardless of customer need, a causal step of strength 0.85; that it falls short of the EBA guidelines on sales staff, a subsumption that is certain on the plan's own terms; that a bonus of up to 60 % of base pay means full reliance on sales pay under the stated membership function; and, by analogy of strength 0.75, that the same design has produced mass mis-selling before.

The analogy is undercut by a real difference: Wells Fargo set daily targets enforced by managers, while this plan's targets are monthly. The graph answers the difference only in part. The decisive feature, pay tied to product counts regardless of need, is shared, so the analogy survives at reduced force. Management's defence, that staff are honest and that customers sign for every product, is answered by the regulator's account of the Wells Fargo case, which traced it to the design of an unmonitored incentive programme rather than to a few dishonest individuals. Box 1 gives the checker's explanation.

**Box 1.** Attribution, contrast and counterfactual for the conclusion, generated from `examples/graphs/bank-personnel-management.json`.

<!-- BEGIN GENERATED: xai-bank-personnel-management -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.70, against 0.00 with no premise established; Shapley values):
  - F1 +0.22 — Plan (hypothetical): a bonus for each card, overdraft and insurance policy sold, up to 60% of base pay, against monthly branch targets
  - F2 +0.22 — The plan has no qualitative criteria (complaints, cancellations, suitability), no deferral and no malus or clawback
  - E1 +0.22 — Wells Fargo (2016): spurred by sales targets and incentive pay, employees opened more than two million accounts that customers may not have authorised; the CFPB fined the bank $100 million
  - E2 +0.04 — The regulator traced the Wells Fargo case to an incentive programme that was not monitored carefully, which thousands of employees gamed; the cause was the design, not a few dishonest people
  - X1 -0.01 — Our staff are honest, and every customer signs for each product

**Why this conclusion and not the alternative (contrast).**
- C1 (0.70) rather than objection X1 (0.30) against C1: it is answered by E2.
- C1 (0.70) rather than objection X2 (0.30) against I3: it is answered by K1.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if E1 falls below 0.50 (now 0.95; a change of 0.45).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-bank-personnel-management -->

The conclusion, that the plan carries a high risk of mis-selling, falls short of the guidelines and should be redesigned before launch, reaches 0.70. It can be no stronger than the analogy because the three findings are combined in one step. The attribution shows that the two features of the plan and the precedent carry the conclusion in equal shares, and the counterfactual shows that the precedent is the input closest to tipping it. The redesign attached to the conclusion caps the sales bonus well below base pay, weights it on quality measures such as complaints, cancellations within ninety days and suitability reviews, defers part of it with malus and clawback, and monitors outcomes by branch and seller. The same data, broken down by gender, also feed the bank's pay-transparency reporting.

## 6. Discussion

The skill's main contribution is to keep the discussion on design. Debates about sales incentives easily become debates about the honesty of staff, which are unanswerable and beside the point. The rules locate the problem in incentives and controls, and so does the graph: the honesty objection is answered with evidence about design, and the remedy is a change of design.

The second contribution is graded honesty about precedent. An analogy to a famous scandal is rhetorically powerful and logically fragile. The graph gives it a strength, lets differences weaken it, and shows how much of the conclusion depends on it. A reader who sets the precedent aside still has a plan that breaks the guidelines and relies fully on sales pay, which is reason enough to redesign it, but loses the strongest evidence that the risk is practical.

The third is that fairness enters the same argument. Pay and promotion decisions in banks are subject to pay-transparency and anti-discrimination rules as well as to conduct rules, and the data needed to monitor conduct are largely the data needed to test fairness. The skill treats both as computations on the same records, with results reported in aggregate.

## 7. Limitations

The skill does not give legal or regulatory advice, and the rules it cites change, are transposed differently by member states and apply outside the European Union only where national supervisors adopt them; the version in force must be checked. The worked case is hypothetical, and its strengths are judgements. The causal layer is qualitative: it shows the direction of effects, not their size, which would require data from the bank itself. Monitoring staff raises data-protection and labour-law questions that must be settled before any monitoring begins. The skill has not been evaluated empirically. Natural evaluations would compare its findings on real remuneration plans with supervisors' findings on the same plans, and would follow redesigned plans to see whether complaints and cancellations fall.

## 8. Conclusion

How a bank pays its staff is a statement of what it wants them to do. A skill that tests the statement against supervisory rules, draws the mechanism by which it will work and be gamed, weighs precedent honestly and answers management's defences with evidence makes that statement readable before customers pay for it.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/bank-personnel-management`; worked case in `examples/bank-personnel-management.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

CFPB, Consumer Financial Protection Bureau (2016). *Consumer Financial Protection Bureau fines Wells Fargo $100 million for widespread illegal practice of secretly opening unauthorized accounts* (press release and prepared remarks of the Director, 8 September 2016).

Directive 2013/36/EU of the European Parliament and of the Council of 26 June 2013 on access to the activity of credit institutions and the prudential supervision of credit institutions (Capital Requirements Directive), Art. 94.

Directive (EU) 2019/1937 of the European Parliament and of the Council of 23 October 2019 on the protection of persons who report breaches of Union law.

Directive (EU) 2023/970 of the European Parliament and of the Council of 10 May 2023 to strengthen the application of the principle of equal pay for equal work or work of equal value between men and women through pay transparency and enforcement mechanisms.

EBA, European Banking Authority (2016). *Guidelines on remuneration policies and practices related to the sale and provision of retail banking products and services* (EBA/GL/2016/06).

EBA, European Banking Authority (2021). *Guidelines on sound remuneration policies under Directive 2013/36/EU* (EBA/GL/2021/04).

Egan, M., Matvos, G., & Seru, A. (2019). The market for financial adviser misconduct. *Journal of Political Economy, 127*(1), 233–295.

Gneezy, U., Meier, S., & Rey-Biel, P. (2011). When and why incentives (don't) work to modify behavior. *Journal of Economic Perspectives, 25*(4), 191–210.

Holmström, B., & Milgrom, P. (1991). Multitask principal–agent analyses: Incentive contracts, asset ownership, and job design. *Journal of Law, Economics, & Organization, 7*(Special Issue), 24–52.

Kerr, S. (1975). On the folly of rewarding A, while hoping for B. *Academy of Management Journal, 18*(4), 769–783.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Uniform Guidelines on Employee Selection Procedures (1978), 29 CFR § 1607.4(D).

## How to cite

```bibtex
@techreport{topal2026bankpersonnel,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Incentives, Conduct and Fairness: An Explainable Skill for Bank Personnel Management},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-20},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
