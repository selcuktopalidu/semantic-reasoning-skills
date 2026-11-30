# Hospital management

Shared management methods (evidence, measures, causal evaluation, queueing formulas, decision analysis, people and data) are in `references/management-methods.md`; this file adds what is specific to hospitals.

## Contents
1. Safety first, and who decides
2. Patient flow and bed capacity
3. Quality and safety
4. Staffing
5. Money: case-mix, cost and capacity
6. Standards, accreditation and patients' rights
7. Did it work? Evaluating changes in a hospital
8. Ethics and equity
9. Graph pattern and checklist

## 1. Safety first, and who decides

Separate managerial decisions (capacity, scheduling, staffing levels, purchasing, process) from clinical decisions, which belong to clinicians and clinical guidelines. A managerial recommendation that would change clinical care must say so, name the clinical owner, and come with a safety measure that would show harm.

## 2. Patient flow and bed capacity

- Demand has a shape: arrivals to the emergency department peak by hour and weekday; elective admissions are scheduled and can be smoothed. Analyse by hour and day, not by annual average.
- Occupancy and length of stay are linked by Little's law: average occupied beds = admissions per day × average length of stay.
- A ward is a queue with beds as servers. As occupancy approaches capacity, waits for a bed (and emergency-department boarding) rise steeply; Erlang C gives the probability of waiting and the mean wait under simple assumptions, and simulation handles the rest. Simulation work found that risks of bed shortages rise sharply once average occupancy exceeds about 85% (Bagust, Place & Posnett 1999).
- Levers: capacity (beds and the staff to run them), length of stay (discharge planning, discharge earlier in the day, weekend discharges, delays waiting for tests or transport), and variability (smoothing elective admissions across the week reduces peaks; Litvak & Fineberg 2013).
- Boarding in the emergency department, cancelled operations and patients placed on the wrong ward are symptoms of the same capacity problem; measure them together.

## 3. Quality and safety

Assess quality through structure, process and outcome (Donabedian 1988), with risk adjustment for outcomes. Errors arise when holes in several defences line up (the "Swiss cheese" model; Reason 2000), so look for system causes rather than individual blame, within a just culture that still holds reckless behaviour to account. Checklists can reduce harm: the WHO Surgical Safety Checklist was followed by fewer deaths and complications in a multinational study (Haynes et al. 2009). Use incident reporting, root-cause analysis and safety indicators (falls, pressure injuries, hospital-acquired infections, medication errors, unplanned readmissions).

## 4. Staffing

Patient outcomes depend on nurse staffing: in a study of surgical patients, each additional patient per nurse was associated with a 7% increase in the odds of death within 30 days (Aiken et al. 2002). Plan staffing from demand by shift, acuity and skill mix; account for absence, training and turnover; watch overtime and fatigue as safety risks. Treat a staffing cut as a safety question, not only a cost question.

## 5. Money: case-mix, cost and capacity

Payment systems based on diagnosis-related groups (or national equivalents) pay per case adjusted for case-mix, which rewards shorter stays and accurate coding and penalises complications only indirectly. Cost per case needs activity-based allocation of overheads; distinguish fixed costs (beds, equipment) from variable ones (drugs, consumables) and from step costs (a new ward needs a new nursing team). A bed is capacity only with the staff to run it.

## 6. Standards, accreditation and patients' rights

Accreditation standards (for example Joint Commission International; in Turkey the Ministry of Health's Health Quality Standards, *Sağlıkta Kalite Standartları*) define expected processes. Patients' rights, consent and confidentiality apply to every managerial change that touches patients. Health data are a special category under data-protection law (GDPR; Turkey's KVKK, Law No. 6698): use aggregated, de-identified data for management analysis.

## 7. Did it work? Evaluating changes in a hospital

Hospital measures are seasonal (winter respiratory peaks), trend over time, and regress to the mean (a ward chosen because of a bad month will usually look better the next month). Evaluate changes with interrupted time series or a comparison ward (difference-in-differences), adjust outcomes for case-mix, and pair every efficiency measure with a counter-measure of harm: shorter stays with readmissions, faster discharge with returns to the emergency department, fewer staff hours with incidents.

## 8. Ethics and equity

Efficiency gains must not shift harm to groups who are less able to complain. Check effects by age, insurance status, language and distance; make triage and prioritisation rules explicit and clinically owned.

## 9. Graph pattern and checklist

Capacity questions: facts with dates (beds, admissions by day, length of stay), a computation step for occupancy and waits with the model as an `assumption`, options as claims with their computed effects, safety and cost as criteria, clinicians' and patients' concerns as objections, readmissions or harm measures as counter-metrics, and a gap for data that would validate the model.

Checklist: the decision and its owner; demand by hour and day; occupancy and length of stay; the queueing calculation and its assumptions; options including process changes; staffing and safety implications; costs (fixed, variable, step); counter-metrics; evaluation design; equity effects; data protection.

## References

Aiken, L. H., Clarke, S. P., Sloane, D. M., Sochalski, J., & Silber, J. H. (2002). Hospital nurse staffing and patient mortality, nurse burnout, and job dissatisfaction. *JAMA, 288*(16), 1987–1993. · Bagust, A., Place, M., & Posnett, J. W. (1999). Dynamics of bed use in accommodating emergency admissions: Stochastic simulation model. *BMJ, 319*(7203), 155–158. · Donabedian, A. (1988). The quality of care: How can it be assessed? *JAMA, 260*(12), 1743–1748. · Haynes, A. B., et al. (2009). A surgical safety checklist to reduce morbidity and mortality in a global population. *New England Journal of Medicine, 360*(5), 491–499. · Litvak, E., & Fineberg, H. V. (2013). Smoothing the way to high quality, safety, and efficiency. *New England Journal of Medicine, 369*(17), 1581–1583. · Reason, J. (2000). Human error: Models and management. *BMJ, 320*(7237), 768–770.
