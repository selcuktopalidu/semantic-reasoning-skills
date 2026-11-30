# Competence, Form, Cause, Subject and Purpose: An Explainable Skill for Reviewing Administrative Acts

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-16 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

An administrative act can be wrong in five different ways. In Turkish law, which follows the French model, an act is reviewed for its competence, form, cause, subject matter and purpose, and a defect in any one of them is a ground of annulment. This structure suits explicit reasoning unusually well, because each element can be tested separately and each defect is an independent route to the same result. This report presents an open Agent Skill that builds the review of an administrative act as a semantic reasoning graph. Each element is checked against its own rule, and each defect becomes a claim. The administration's best answers, such as a delegation it may rely on or the discretion it claims, become objections that the graph must answer. The remedies, annulment, a stay of execution and compensation, become separate conclusions with their own premises, and the time limit for bringing an action is computed rather than estimated. A comparative map relates the five elements to the grounds of review in English, European Union, German and United States law. In the worked case, a university cancels a doctoral student's registration by counting semesters that should not count; the graph shows two independent defects, the conditions for a stay, and the last day to file.

**Keywords:** administrative law; judicial review; administrative act; annulment; stay of execution; discretion; argumentation; explainable AI; large language models

---

## 1. Introduction

Administrative decisions reach people in large numbers and with short deadlines. A permit refused, a registration cancelled, a tax assessed, a civil servant transferred: each is an act that can be challenged, and in Turkey the action must usually be brought within sixty days. People affected by such acts often cannot afford a specialist in time, and language-model assistants are increasingly where they look first. What they get is usually a description of the law in general terms, not an analysis of their act.

Review of administrative action has a structure that makes a better answer possible. The general legal-reasoning skill of this collection already treats the five elements of an administrative act as separate points of attack (Topal, 2026b, §5). The skill described here develops that observation into a complete method. It covers each element with its typical defects, the line between bound and discretionary powers, null acts and delegation, the remedies and their separate conditions, and the arithmetic of deadlines. It sits beside a companion skill for constitutional and human-rights questions (Topal, 2026c), with which it shares the proportionality test, and it uses the graph format and checker of the framework (Topal, 2026a).

There is a second reason to care. Administrations themselves are beginning to use automated tools to prepare or take decisions, and a review method that states its reasons element by element is also a way to audit such decisions. Citron (2008) argued that automation can erode the procedural safeguards of administrative law unless they are rebuilt for it; Coglianese and Lehr (2017) argued that machine-learning tools can be used consistently with administrative law if they are designed with its principles in mind. Both lines of argument assume that the grounds of review can be stated precisely. The five elements are one such statement.

## 2. The five elements

Art. 2(1)(a) of the Administrative Procedure Law (İYUK, Law No. 2577) allows an action for annulment against an act that is unlawful in respect of competence (*yetki*), form (*şekil*), cause (*sebep*), subject matter (*konu*) or purpose (*maksat*). Table 1 summarises what each element asks and how a defect appears in the graph.

**Table 1.** The five elements of an administrative act, their typical defects and their form in the graph.

| element | question | typical defects | in the graph |
|---|---|---|---|
| competence | Did the authority that acted hold the power, in time, place and subject? | wrong authority; delegation without legal basis; acting after the power lapsed; usurpation | rule: the norm that confers the power; fact: who signed and under what delegation |
| form | Were the required procedure and form followed? | no hearing or defence; no reasons where reasons are required; missing consultation; wrong form | rule: the procedural requirement; objection: that the defect is minor and could not have changed the outcome |
| cause | Do the facts the act relies on exist, and are they correctly qualified? | facts that did not occur; wrong legal qualification; facts not established | evidence and computation steps on the file; claim: the ground does not exist |
| subject matter | Is the effect of the act one the law allows? | a measure outside the legal range; a sanction the law does not provide; disproportion | rule: the permitted range of measures; proportionality where the law requires it |
| purpose | Was the power used for the public interest and the purpose for which it was given? | misuse of power; a private or political aim; a disguised sanction | evidence of motive and of comparable cases; usually indirect, with lower confidence |

Two refinements matter in practice. A competence defect so gross that the act cannot be attributed to the administration at all, such as a decision taken by a person with no public office, makes the act null (*yok hükmünde*). A null act produces no legal effect and its nullity can be raised without regard to the usual deadline, so the skill tests for it before the ordinary grounds. The second refinement is delegation. A power can be transferred to another authority only where the law allows it. Delegating competence moves the power; delegating the authority to sign leaves the power where it was and only changes who signs. The administration's most common answer to a competence objection is that a delegation exists, so the skill records that answer as an objection and asks for the delegation decision as a gap.

## 3. Bound and discretionary powers

Art. 125 of the Constitution limits judicial review to legality: the courts may not review the expediency of an act or take away the administration's discretion. İYUK Art. 2(2) repeats the rule. Administrations sometimes read this as a shield for any decision they describe as academic, technical or managerial. The skill draws the line where the norm draws it. When the law fixes the conditions and the consequence, such as a maximum period of study after which registration ends, whether the conditions are met is a bound question and the court reviews it in full. When the law leaves a choice, the court reviews whether the choice stayed within its limits: the public interest, equality of treatment, proportionality and the purpose of the power. In the graph a claim of discretion is an objection, and the rule that answers it is the text of the norm.

## 4. Remedies and time

An action for annulment asks the court to set the act aside; a full-remedy action asks for compensation for damage caused by an act or by an administrative action (İYUK Art. 2(1)(a) and (b)). The skill treats each as a separate conclusion, because each has its own premises: annulment needs a defect; compensation needs a basis of liability (usually a service fault), damage and causation.

A stay of execution is a third conclusion. Under Art. 125 of the Constitution and İYUK Art. 27(2), a court may stay an act only if both conditions hold: implementing it would cause harm that is difficult or impossible to repair, and it is manifestly unlawful. The skill draws the two conditions as premises of one step, so that a strong case on the merits cannot hide weak evidence of harm, or the reverse. Because granting a stay is a judgement of the court, the step is a default with a stated strength, not a deduction.

Time limits are computations. The period for bringing an action is sixty days before the administrative courts and the Council of State and thirty days before the tax courts (İYUK Art. 7). It runs from the day after written notification. A period whose last day falls on an official holiday ends on the next working day, and one that would end during the judicial recess is extended by seven days from the recess's end (Art. 8). An application to the administration to withdraw or amend the act, made within the period, suspends it (Art. 11), and silence for thirty days counts as rejection (Arts. 10 and 11). Compensation for administrative actions must first be claimed from the administration within one year of learning of the action and in any case within five years of it (Art. 13). The skill computes the last day in a deduction step, shows the formula, and treats an error here as the most expensive mistake it could make.

Other systems divide the same ground differently, and the skill maps them onto the five elements as rough correspondences rather than equivalences. In English law the grounds of judicial review are commonly stated as illegality, irrationality and procedural impropriety (*Council of Civil Service Unions v Minister for the Civil Service*, 1985). Art. 263 of the Treaty on the Functioning of the European Union lists lack of competence, infringement of an essential procedural requirement, infringement of the Treaties or of any rule of law relating to their application, and misuse of powers; Art. 41 of the Charter adds a right to good administration. German law reviews discretion for whether it was exercised according to the purpose of the authorisation and within its legal limits (§ 40 VwVfG; § 114 VwGO). The United States Administrative Procedure Act asks whether agency action was arbitrary, capricious or otherwise unlawful, in excess of statutory authority, or taken without the procedure the law requires (5 U.S.C. § 706(2)); since *Loper Bright Enterprises v. Raimondo* (2024), courts decide questions of statutory interpretation independently instead of deferring to the agency's reading.

## 5. A worked case

On 16 November 2026 a rectorate notified a doctoral student that her registration was cancelled because she had exceeded the maximum period of twelve semesters. She had been enrolled for twelve semesters, two of them under a registration freeze approved by the Institute Board. The graduate regulation, hypothetical in its article numbers, says that frozen semesters do not count and that deregistration is decided by the Institute Board. The act was signed by a vice-rector and cites no delegation. Figure 1 gives the argument as the outline the checker prints, conclusion by conclusion.

**Figure 1.** The review as an argument outline (`rgraph.py render --format outline` on `examples/graphs/administrative-law-reasoning.json`). Each conclusion is followed by the step that supports it, the step's premises, and the attacks with their answers.

<!-- BEGIN GENERATED: outline-administrative-law-reasoning -->
```text
[C1] conclusion: The deregistration is unlawful and should be annulled: its ground does not exist, and the authority that took it lacked competence unless a delegation is shown  (v 0.95)
  ⇐ [I3] step deduction.modus_ponens  (MP · v 0.95)
    ├─ [K1] claim: The ground of the act does not exist: she has used 10 of 12 semesters  (v 0.95)
      ⇐ [I1] step deduction.computation  (Calc · v 0.95)
        ├─ [F2] evidence: She has been enrolled for 12 semesters, two of them under a registration freeze approved by the Institute Board in 2023-24  (p 0.95)
        ├─ [R1] rule: Graduate regulation (hypothetical), Art. X: semesters of an approved registration freeze do not count towards the maximum period
    ├─ [R3] rule: İYUK Art. 2(1)(a): an act unlawful in competence, form, cause, subject matter or purpose is annulled
  ⇐ [I4] step deduction.modus_ponens  (MP · v 0.70)
    ├─ [K2] claim: Competence defect: the act was taken by an authority the regulation does not empower  (v 0.70)
      ⇐ [I2] step deduction.subsumption  (Sub · v 1.00)
        ├─ [R2] rule: Graduate regulation (hypothetical), Art. Y: deregistration is decided by the Institute Board
        ├─ [F3] fact: The act was signed by a vice-rector and cites no delegation
      ✗ attacked by: [X1] objection: The rectorate may hold a delegation from the Institute Board  (μ 0.40)
        ✗ attacked by: [E1] evidence: No delegation is cited in the act, and a power can be delegated only where the law allows it  (p 0.90)
    ├─ [R3] rule: İYUK Art. 2(1)(a): an act unlawful in competence, form, cause, subject matter or purpose is annulled
  ✗ attacked by: [X2] objection: Academic decisions fall within the administration's discretion  (μ 0.30)
    ✗ attacked by: [R4] rule: Constitution Art. 125: courts review legality; whether a statutory period has run is a bound question, not a matter of discretion

[C2] conclusion: A stay of execution should be requested; both conditions appear to be met  (v 0.80)
  ⇐ [I5] step defeasible.default  (DMP · s 0.80 · v 0.80)
    ├─ [F4] fact: Deregistration ends her stipend and laboratory access; her thesis defence is set for February 2027
    ├─ [K1] claim: The ground of the act does not exist: she has used 10 of 12 semesters  (v 0.95)
      … (expanded above)
    ├─ [R5] rule: Constitution Art. 125 and İYUK Art. 27(2): a stay needs both harm difficult or impossible to repair and manifest unlawfulness

[C3] conclusion: The action must be filed by Friday 15 January 2027  (v 1.00)
  ⇐ [I6] step deduction.computation  (Calc · v 1.00)
    ├─ [F1] fact: Notified on 16 Nov 2026: the rectorate cancels Ms A.K.'s registration for exceeding the maximum doctoral period of 12 semesters
    ├─ [R6] rule: İYUK Arts. 7-8: 60 days from the day after written notification; a last day on a holiday moves to the next working day
```
<!-- END GENERATED: outline-administrative-law-reasoning -->

The cause defect is arithmetic: twelve semesters less two frozen ones leaves ten, below the maximum. Its support of 0.95 reflects only the small doubt that the freeze approvals are what they appear to be. The competence defect is a subsumption under the regulation, and it is weaker because a delegation decision might exist somewhere in the file. The absence of any reference to delegation in the act answers that objection only in part, so the defect carries 0.70. The two defects are independent routes to annulment, and the conclusion takes the stronger, 0.95. The administration's appeal to discretion is answered by the text of the rule, which makes the expiry of the period a bound question.

The stay of execution combines the cause defect, which makes the unlawfulness manifest, with the harm: deregistration ends the student's stipend and laboratory access before a thesis defence set for February 2027. Its support of 0.80 is the strength of the default rule that a court will grant a stay when both conditions are shown. The deadline is a pure computation: sixty days from 17 November 2026 end on Friday 15 January 2027, a working day outside the judicial recess.

## 6. Discussion

The element-wise structure changes what an explanation can say. A conventional memorandum states that an act is unlawful and lists reasons. The graph says which defect decides the case, whether any other would have sufficed, and how far each premise would have to move before the conclusion fell. In the worked case the counterfactual analysis finds no single premise whose change would overturn the annulment, because it rests on two independent defects. That is precisely the information a student deciding whether to sue, or a university deciding whether to withdraw its act, needs.

Separating remedies from one another has a similar effect. Users often run together whether an act is unlawful, whether it can be suspended now and whether damages are available. Each has different premises and a different standard. Keeping them apart prevents a strong merits case from being presented as an assured stay, and it keeps the deadline, which is certain, apart from the merits, which are not.

The same structure is useful for administrations auditing their own decisions, including decisions prepared by software. Each element names a question the decision record must answer: who decided and on what authority, what procedure was followed, which facts were relied on and how they were established, which measure was chosen from which range, and for what purpose. A record that cannot answer one of these questions is a defect waiting to be found.

## 7. Limitations

The skill structures review; it is not legal advice, and it does not replace a lawyer where one is available. Statutes, regulations and case law change, and the time limits in particular must be checked against the text in force on the date of notification. Special procedures with shorter periods, such as those for tenders or for some urgent matters, are outside the general rules described here. The comparative map is deliberately rough: the English, European, German and United States grounds grew from different traditions, and the correspondences hide real differences. Evidence of improper purpose is usually indirect, and the skill can only grade it. The skill has not been evaluated empirically. Natural evaluations would compare its analyses with decided cases and would measure how often users who rely on it identify the correct deadline and the decisive defect.

## 8. Conclusion

Administrative review already divides an act into elements; a graph keeps the division visible. Testing each element against its own rule, answering the administration's best objections explicitly, keeping the remedies apart and computing the deadline produce an analysis that a citizen can act on and an administration can check.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/administrative-law-reasoning`; worked case in `examples/administrative-law-reasoning.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Charter of Fundamental Rights of the European Union, Art. 41.

Citron, D. K. (2008). Technological due process. *Washington University Law Review, 85*(6), 1249–1313.

Coglianese, C., & Lehr, D. (2017). Regulating by robot: Administrative decision making in the machine-learning era. *Georgetown Law Journal, 105*(5), 1147–1223.

Constitution of the Republic of Türkiye (1982), Art. 125.

*Council of Civil Service Unions v Minister for the Civil Service* [1985] AC 374 (HL).

İdari Yargılama Usulü Kanunu (Administrative Procedure Law), Law No. 2577 of 6 January 1982, Arts. 2, 7, 8, 10, 11, 13 and 27.

*Loper Bright Enterprises v. Raimondo*, 603 U.S. 369 (2024).

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Topal, S. (2026b). *Defeasible Subsumption with Graded Open Texture: An Explainable Legal-Reasoning Skill for Language-Model Assistants* (Technical Report SRS-2026-02). İzmir Demokrasi University.

Topal, S. (2026c). *Rights, Limits and Proportionality as an Argument Graph: An Explainable Skill for Public-Law Reasoning* (Technical Report SRS-2026-15). İzmir Demokrasi University.

Treaty on the Functioning of the European Union, Art. 263.

United States Code, Title 5, § 706 (Administrative Procedure Act, scope of review).

Verwaltungsgerichtsordnung (VwGO), § 114; Verwaltungsverfahrensgesetz (VwVfG), § 40.

## How to cite

```bibtex
@techreport{topal2026adminlaw,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Competence, Form, Cause, Subject and Purpose: An Explainable Skill for Reviewing Administrative Acts},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-16},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
