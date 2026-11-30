# Personas as Evidence-Bound Models: Fuzzy Clustering, Coverage and Explainable Persona Analysis

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-22 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Personas, the named and illustrated archetypes that design teams use to represent their users, are popular, persuasive and often unfounded. A persona invented in a workshop looks the same as one derived from research, and language models can now produce vivid personas with no data behind them at all. This report presents an open Agent Skill that treats each persona as a model making checkable claims: that a group of real users exists, that it has a certain size, and that its members share attributes that matter for design. Interviews, analytics and other sources are evidence with stated confidence. Fuzzy c-means clustering gives each user a degree of membership in each cluster, from which persona sizes and coverage are computed. Explicit rules decide when a persona should be split and when it is merely an assumption, and objections about small samples are drawn as undercutters that other evidence must answer. In the worked case, three draft personas for a city's services app are checked against analytics for 12,000 users, twenty interviews and call-centre logs: one persona is kept, one is split, one is relabelled as an assumption, and 22 % of users turn out to fit none of them.

**Keywords:** personas; user research; human–computer interaction; fuzzy c-means; clustering; data-driven personas; coverage; argumentation; explainable AI; large language models

---

## 1. Introduction

Cooper (1999) introduced personas as precise descriptions of hypothetical users and their goals, to keep designers from designing for an "elastic user" who stretches to fit every feature. The method spread quickly. Pruitt and Grudin (2003) described how a large software company used personas to engage a whole development organisation, and argued that their value lies partly in communication and partly in focusing design. The method also attracted sharp criticism. Chapman and Milham (2006) argued that personas cannot be verified, because it is rarely clear how a persona relates to any real population, and that their apparent precision is therefore misleading. Studies of practice found that many designers used personas for communication rather than for design decisions, and that some found them too abstract or misleading to be useful (Matthews, Judge & Whittaker, 2012).

Data-driven personas were one response: build personas from behavioural data, by clustering or related methods, so that each rests on observed users. A survey of fifteen years of this work describes a wide range of methods and a persistent difficulty in validating the results (Salminen et al., 2021). Language models add a new pressure. They can generate an attractive persona set for any product in seconds, complete with names, quotes and photographs, and nothing in the output distinguishes invention from evidence.

The skill described here takes Chapman and Milham's criticism as a specification. If personas cannot be verified as they are usually written, they should be written so that they can be. Each persona becomes a set of claims in a semantic reasoning graph (Topal, 2026a), each claim is tied to its evidence, and the persona set as a whole is tested for how much of the user population it actually describes.

## 2. What a persona claims

A persona makes four kinds of claim, usually implicitly. It claims that a group of real users exists, distinct enough to design for separately. It claims a size, at least roughly: a persona that describes thirty of twelve thousand users is a poor guide to design priorities. It claims attributes, goals, contexts and frustrations that the group's members share. And it claims that those attributes matter to the design, that a designer who served this persona well would make different choices from one who did not.

Each claim has a natural test. Existence and attributes need evidence, from interviews, observation, analytics, support logs or surveys. Size needs a computation on data that cover the population. Design relevance needs a rule: what difference in attributes is large enough to justify a separate persona? The illustrative details that make a persona memorable, a name, a photograph, a quotation, make no claims and are labelled as illustrative so that no one mistakes them for findings.

## 3. Evidence, clusters and coverage

Qualitative interviews establish goals and contexts but cannot establish size. How many interviews are enough depends on the purpose; in one systematic study of saturation, most themes appeared within the first twelve interviews and the basic elements of the main themes within six (Guest, Bunce & Johnson, 2006). The skill uses that finding as a guide for planning research, not as a threshold that makes any persona valid.

Analytics establish size but not goals. The skill's default clustering method is fuzzy c-means (Bezdek, 1981), which gives each user a degree of membership in each cluster, the degrees summing to one. Fuzzy membership suits personas better than hard assignment for two reasons. Real users mix behaviours, and a user who is 0.5 commuter and 0.5 occasional visitor is better described that way than forced into one group. And membership degrees allow two statistics that hard clustering hides. The first is the number of strong members, users whose membership in a cluster exceeds a stated threshold such as 0.7, which measures how many users a persona built on that cluster really describes. The second is coverage: the share of users whose membership is below a stated threshold, such as 0.4, in every cluster. Those users fit no persona well, and a design built only for the personas will serve them by accident if at all.

The two kinds of evidence answer different questions, so the skill looks for agreement between them. A cluster with no qualitative account is a pattern without a story; a story with no cluster may describe people who are rare, or people the analytics cannot see. The second case matters: users who struggle with a service, or never manage to use it, leave little trace in usage data. The skill therefore treats the absence of a cluster as weak evidence against a persona only when the persona's members would be visible in the data.

## 4. The skill

A persona analysis starts by fixing the product, the design decisions the personas are meant to inform and the population they should represent, including non-users where they matter. Sources are evidence nodes with confidences: each interview finding, each analytics result, each log or survey figure. Cluster sizes and coverage are computations with their formulas shown. Two rules carry most of the judgement. A persona whose members form distinct groups on attributes that change design decisions is split. A persona without supporting data is an assumption to test, not a design target. Objections about weak evidence, such as a small number of interviews, are drawn as undercutters of the step they question, because they challenge the inference rather than the facts, and other evidence can answer them. People not represented in any source appear as gaps, with a research action attached.

## 5. A worked case

A city's services app, hypothetical for this report, has three draft personas: P1, a "busy commuter"; P2, an "assisted user"; and P3, a "young early adopter". The team has six months of analytics for 12,000 active users, clustered with fuzzy c-means on nine usage features into three clusters; twenty interviews; and call-centre logs. Table 1 sets out what supports each persona.

**Table 1.** Evidence behind each draft persona.

| persona | analytics | interviews | other sources | finding |
|---|---|---|---|---|
| P1 busy commuter | cluster 1: 3,720 users with membership ≥ 0.7 (31 %) | 8 of 20 | — | supported; two groups inside |
| P2 assisted user | no cluster | 5, all aged over 65 | 30 % of call-centre calls | supported, with a small interview base |
| P3 young early adopter | no matching cluster | none | a team workshop | an assumption |
| none | 2,640 users (22 %) below 0.4 in every cluster | — | — | not covered |

Figure 1 shows the argument as the checker prints it, from the conclusion down to the sources.

**Figure 1.** The persona review as an argument outline (`rgraph.py render --format outline` on `examples/graphs/persona-analysis.json`).

<!-- BEGIN GENERATED: outline-persona-analysis -->
```text
[C1] conclusion: Keep P2; split P1 into two personas; drop P3 as a design target; study the 22% whom no persona describes  (v 0.60)
  ⇐ [I6] step defeasible.default  (DMP · s 0.85 · v 0.60)
    ├─ [K2] claim: P1 should be split into drivers who mostly pay for parking and non-drivers who mostly pay bills  (v 0.85)
      ⇐ [I2] step deduction.subsumption  (Sub · v 0.85)
        ├─ [K1] claim: P1 'busy commuter' matches cluster 1, with 3,720 strong members (31%)  (v 1.00)
          ⇐ [I1] step deduction.computation  (Calc · v 1.00)
            ├─ [F1] fact: App analytics (hypothetical, June–November 2026): 12,000 active users; fuzzy c-means with three clusters on nine usage features
          ⇐ supports: [E1] evidence: 8 of 20 interviewees pay bills or book services in one short session on the move  (p 0.90)
        ├─ [E2] evidence: Within cluster 1, two groups separate on use of the parking feature and on age  (p 0.85)
        ├─ [R1] rule: Split a persona whose members form distinct groups on attributes that change design decisions
    ├─ [K3] claim: P2 'assisted user' is supported  (v 0.60)
      ⇐ [I3] step defeasible.default  (DMP · s 0.80 · v 0.60)
        ├─ [E3] evidence: Five interviewees aged over 65 could not finish an online form without help  (p 0.90)
        ├─ [E4] evidence: Call-centre logs: 30% of calls come from residents who could not finish an online form  (p 0.90)
        ⊘ undercut by: [X1] objection: Five interviews are too few to found a persona on  (μ 0.50)
          ✗ attacked by: [E4] evidence: Call-centre logs: 30% of calls come from residents who could not finish an online form  (p 0.90)
    ├─ [K4] claim: P3 is unsupported: treat it as an assumption to test  (v 1.00)
      ⇐ [I4] step deduction.subsumption  (Sub · v 1.00)
        ├─ [F2] fact: P3 'young early adopter' came from a team workshop; no cluster or interview matches it
        ├─ [R2] rule: A persona without supporting data is an assumption to test, not a design target
    ├─ [K5] claim: 22% of users (2,640) fit no persona well  (v 1.00)
      ⇐ [I5] step deduction.computation  (Calc · v 1.00)
        ├─ [F1] fact: App analytics (hypothetical, June–November 2026): 12,000 active users; fuzzy c-means with three clusters on nine usage features
```
<!-- END GENERATED: outline-persona-analysis -->

P1 is the best-supported persona: its cluster has 3,720 strong members, and eight interviews describe the same short sessions on the move. But within the cluster two groups separate on age and on use of the parking feature. Since drivers who mostly pay for parking and non-drivers who mostly pay bills need different things on the home screen, the splitting rule applies and P1 becomes two personas.

P2 has no cluster, which is what one would expect of people who often fail to complete tasks in the app. Five interviews describe the need, and the call-centre logs show its scale: three calls in ten come from residents unable to finish an online form. The objection that five interviews are too few to found a persona on undercuts the step that supports P2, and the logs answer it only in part, with weight 0.6. P2 is kept, at support 0.60.

P3 came from a workshop, and nothing in the analytics or the interviews matches it. The rule for unsupported personas relabels it as an assumption to test. Finally, the coverage computation finds that 2,640 users, 22 % of the active population, have no membership above 0.4 in any cluster. The conclusion, to keep P2, split P1, stop designing for P3 and study the uncovered fifth, reaches 0.60, limited by the evidence for P2.

## 6. Discussion

The most useful number in the worked case is the one persona work rarely reports. Coverage shows how much of the population the persona set describes, and in this case more than a fifth of active users, and an unknown number of non-users, are described by none of the personas. Reporting coverage turns a persona set from a portrait gallery into a model with a known fit.

The second lesson concerns the kinds of evidence. P2 would have been lost by a purely data-driven method and P3 would have survived a purely workshop-driven one. Treating interviews, analytics and logs as separate evidence with separate weaknesses, and asking where they agree, avoids both errors.

The third concerns generated personas. Nothing in the method depends on how a persona was drafted. A persona produced by a language model enters the graph exactly as P3 did, as a draft whose claims need evidence, and the same rules apply. That makes the skill a practical check on synthetic personas: it lets a team use generated drafts as hypotheses while preventing them from becoming design targets by default.

## 7. Limitations

The worked case is hypothetical, and its thresholds for strong membership and coverage are choices that should be stated and varied. Fuzzy c-means depends on the features chosen, their scaling and the number of clusters; different choices give different clusters, and the skill can report that sensitivity but not remove it. Interviews and logs carry their own biases of selection and recall. Data about users, especially about vulnerable groups, are personal data and must be collected and analysed lawfully. The skill has not been evaluated empirically. Natural evaluations would compare persona sets produced with and without the skill on the same data, and would test whether designs based on evidence-bound personas serve users better, including the users that conventional persona sets leave out.

## 8. Conclusion

A persona is a claim about real people. Writing it as one, with its evidence, its size, the rule that makes it distinct and the share of users it leaves out, keeps what makes personas useful and removes what made them unverifiable.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/persona-analysis`; worked case in `examples/persona-analysis.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Bezdek, J. C. (1981). *Pattern Recognition with Fuzzy Objective Function Algorithms*. Plenum Press.

Chapman, C. N., & Milham, R. P. (2006). The personas' new clothes: Methodological and practical arguments against a popular method. *Proceedings of the Human Factors and Ergonomics Society Annual Meeting, 50*(5), 634–636.

Cooper, A. (1999). *The Inmates Are Running the Asylum*. Sams.

Guest, G., Bunce, A., & Johnson, L. (2006). How many interviews are enough? An experiment with data saturation and variability. *Field Methods, 18*(1), 59–82.

Matthews, T., Judge, T., & Whittaker, S. (2012). How do designers and user experience professionals actually perceive and use personas? In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '12)* (pp. 1219–1228).

Pruitt, J., & Grudin, J. (2003). Personas: Practice and theory. In *Proceedings of the 2003 Conference on Designing for User Experiences (DUX '03)* (pp. 1–15).

Salminen, J., Guan, K., Jung, S.-G., & Jansen, B. J. (2021). A survey of 15 years of data-driven persona development. *International Journal of Human–Computer Interaction, 37*(18).

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

## How to cite

```bibtex
@techreport{topal2026persona,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Personas as Evidence-Bound Models: Fuzzy Clustering, Coverage and Explainable Persona Analysis},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-22},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
