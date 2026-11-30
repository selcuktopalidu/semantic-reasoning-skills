# Bank personnel management

Shared management methods (evidence, measures and gaming, causal evaluation, queueing, risk registers, people and data) are in `references/management-methods.md`; this file adds what is specific to managing people in banks, where incentives meet customers' money and supervisors' rules.

## Contents
1. Scope
2. Workforce planning
3. Incentives and conduct risk
4. Remuneration rules for risk takers
5. Performance management and fairness
6. People controls
7. Law and data
8. Graph pattern and checklist

## 1. Scope

Staffing levels and skills, branch and contact-centre capacity, incentive and remuneration design, performance management, promotion and pay fairness, people-related controls against fraud and misconduct, and compliance with labour, banking and data-protection rules. Fix the jurisdiction and the supervisor (in the EU the national competent authority and the EBA's guidelines; in Turkey the Banking Regulation and Supervision Agency, BDDK).

## 2. Workforce planning

Forecast demand by channel (branch, contact centre, digital) and by hour; staff branches and contact centres as queues (Erlang C in the shared file) against a service-level target; plan skills for migration to digital channels; account for absence, training and turnover. A cut in staff is also a change in waiting times, error rates and conduct pressure.

## 3. Incentives and conduct risk

Poor remuneration policies for sales staff are a key driver of mis-selling. The EBA's Guidelines on remuneration policies and practices related to the sale and provision of retail banking products and services (EBA/GL/2016/06) ask institutions to design remuneration so that it does not create incentives for staff to favour their own or the institution's interests to the detriment of consumers, to take account of qualitative criteria such as compliance and the fair treatment of consumers, and to monitor the outcomes.

The cautionary case is Wells Fargo. In September 2016 the US Consumer Financial Protection Bureau fined the bank $100 million after employees, spurred by sales targets and incentive pay, opened deposit and credit-card accounts that customers had not authorised, more than two million of them by the bank's own analysis; the bank also paid penalties to the Office of the Comptroller of the Currency and the City and County of Los Angeles. The regulator's account stresses that the incentive programme was not carefully monitored, which let employees game it.

Design checks for a sales incentive:

- Does pay depend only on volume, or also on suitability, complaints, cancellations and early closures?
- Are targets attainable without gaming? Do they ratchet up each period?
- Are there caps on variable pay and clawback for products cancelled or found unsuitable within a period?
- Are outcomes monitored by branch and person (complaints, cancellations within 30–90 days, accounts never used, products sold to customers outside the target market)?
- Do managers carry targets that push pressure down the line?

## 4. Remuneration rules for risk takers

For staff whose activities materially affect the bank's risk profile, EU banking law caps variable pay at 100% of fixed pay (200% with shareholder approval), requires a substantial part of variable pay to be deferred over several years and partly paid in instruments, and requires malus and clawback (Directive 2013/36/EU as amended, and the EBA Guidelines on sound remuneration policies). National rules apply outside the EU; check the supervisor's current rules and their proportionality thresholds.

## 5. Performance management and fairness

- Ratings: define criteria in advance, calibrate across managers, and record evidence for each rating; forced distributions create their own problems.
- Fairness analysis: compare like with like (grade, role, tenure, location) before concluding that a group is treated differently, and check for Simpson's paradox. Use adverse-impact ratios as a screen, then investigate causes.
- Pay equity: in the EU the Pay Transparency Directive (2023/970) requires pay reporting by larger employers and a joint pay assessment where an unexplained gender pay gap of at least 5% is not remedied; check national transposition and dates.

## 6. People controls

Segregation of duties and the four-eyes principle for critical transactions; mandatory consecutive leave and job rotation in sensitive roles, which make concealed fraud harder to sustain; access rights reviewed on role changes; fit-and-proper assessment of key function holders; whistleblowing channels protected against retaliation (in the EU, Directive (EU) 2019/1937); training with tests; conduct indicators reviewed by a function independent of sales.

## 7. Law and data

Labour law and collective agreements govern hours, pay changes, transfers and dismissals (in Turkey the Labour Law No. 4857; severance pay remains under Art. 14 of the former Labour Law No. 1475). Monitoring staff and analysing performance data need a lawful basis and proportionality under data-protection law (GDPR; Turkey's KVKK); automated decisions about staff with significant effects are restricted. Report results in aggregate.

## 8. Graph pattern and checklist

The plan or decision is the `question`; its design features are `fact` nodes quoted from the plan; supervisory guidelines and law are `rule` nodes; the incentive mechanism is drawn with `causes` edges, including the gaming paths; precedents are `evidence` used by analogy (`defeasible.analogy`), with relevant differences as undercutters; management's defence ("our staff are honest", "we have controls") is an objection answered by evidence about monitoring and controls; graded risk uses explicit membership functions; remedies are `action` nodes.

Checklist: jurisdiction and supervisor; the population affected; demand and capacity; incentive design and its gaming paths; qualitative criteria, caps, deferral, malus and clawback; monitoring indicators; fairness by group; people controls; labour-law and data-protection constraints; who owns each remedy.
