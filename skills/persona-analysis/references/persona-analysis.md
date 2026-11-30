# Persona analysis with evidence

Shared management methods (evidence, measures, experiments and samples, decisions about people and data) are in `references/management-methods.md`; fuzzy membership is in `references/fuzzy-logic.md`.

## Contents
1. What personas are for
2. Sources of evidence
3. Building personas
4. Evidence discipline
5. Fuzzy membership
6. Validating a persona set
7. How persona work fails
8. Ethics and privacy
9. Graph pattern and checklist

## 1. What personas are for

A persona is a compact model of a group of users: their goals, context, tasks, frustrations and the behaviour that distinguishes them. It helps a team design for specific people instead of an imagined average user (Cooper 1999; Pruitt & Grudin 2003). A persona is a claim about real users and should be held to the standard of any claim: evidence for each attribute, an estimate of how many users it describes, and a test of whether it changes design decisions.

## 2. Sources of evidence

- **Qualitative**: interviews, contextual observation, diary studies, support conversations. They reveal goals and reasons. For a fairly homogeneous group, most themes appear within about twelve interviews (Guest, Bunce & Johnson 2006); heterogeneous groups need more, and each distinct group needs its own sample.
- **Quantitative**: product analytics, surveys, logs, transaction data. They show how common a behaviour is and how it clusters, but rarely why.
- Use both: qualitative work proposes the distinctions, quantitative data size and check them.

## 3. Building personas

Group users by goals and behaviours rather than by demographics. Data-driven approaches cluster users on behavioural variables (k-means, latent class analysis, matrix factorisation) and then interpret the clusters with qualitative evidence; a review of fifteen years of such work describes the methods and their pitfalls (Salminen et al. 2021). Jobs-to-be-done framing (what progress the user is trying to make in a situation) is a useful lens for goals.

## 4. Evidence discipline

- Every attribute of a persona cites its evidence: how many interviews mention it, which survey item or analytics segment shows it, and how large that segment is.
- Narrative details added to make a persona vivid (a name, a photo, a hobby) are labelled illustrative and carry no weight in decisions.
- Do not infer goals from demographics, and do not use protected characteristics unless they matter for the design and the evidence shows it (accessibility needs, for example).
- A persona proposed without evidence is a hypothesis to test, recorded as a gap.

## 5. Fuzzy membership

Real users rarely fit one persona exactly. Fuzzy clustering (fuzzy c-means; Bezdek 1981) gives each user a degree of membership in each persona, summing to one across personas. Report for each persona the share of users whose membership exceeds a stated threshold (for example μ ≥ 0.7), and the share of users who belong to no persona strongly: a large unexplained remainder means the set is incomplete.

## 6. Validating a persona set

- **Coverage**: what share of users does the set describe well?
- **Distinctiveness**: do personas differ on the variables that matter for design, or only in narrative?
- **Stability**: do the same groups appear in another sample or period?
- **Internal coherence**: does a persona hide two groups with different goals (a bimodal behaviour inside one cluster)?
- **Actionability**: does each persona lead to at least one design decision that differs from another persona's?
- **Prediction**: do new users behave as their persona predicts?

## 7. How persona work fails

Personas built from assumptions rather than data, impossible to verify or falsify (Chapman & Milham 2006); personas created once and never updated; personas that practitioners do not actually use in decisions (Matthews, Judge & Whittaker 2012); stereotypes that exclude real users; and averages that describe nobody.

## 8. Ethics and privacy

Use aggregated or pseudonymised data, collected with a lawful basis and for this purpose (GDPR; Turkey's KVKK); never let a persona be traceable to an identifiable person; quote interviewees only with consent; check that the persona set does not leave out groups the service is obliged to serve.

## 9. Graph pattern and checklist

Each persona is a `hypothesis` or `claim`; each attribute is a `claim` supported by `evidence` nodes with their counts; fuzzy memberships and coverage are computed in `deduction.computation` steps; objections cover sample size, sampling bias and bimodality; personas without evidence become `gap` nodes; the conclusion says which personas stand, which should be split or merged, and which should be dropped until evidence exists; research actions close the gaps.

Checklist: the decision the personas will inform; sources and sample sizes; variables used for grouping; evidence per attribute; memberships and coverage; distinctiveness and coherence; stability; actionability; ethics and privacy; plan for updating.

## References

Bezdek, J. C. (1981). *Pattern Recognition with Fuzzy Objective Function Algorithms*. Plenum Press. · Chapman, C. N., & Milham, R. P. (2006). The personas' new clothes: Methodological and practical arguments against a popular method. *Proceedings of the Human Factors and Ergonomics Society Annual Meeting, 50*(5), 634–636. · Cooper, A. (1999). *The Inmates Are Running the Asylum*. Sams. · Guest, G., Bunce, A., & Johnson, L. (2006). How many interviews are enough? An experiment with data saturation and variability. *Field Methods, 18*(1), 59–82. · Matthews, T., Judge, T., & Whittaker, S. (2012). How do designers and user experience professionals actually perceive and use personas? In *Proceedings of CHI 2012* (pp. 1219–1228). · Pruitt, J., & Grudin, J. (2003). Personas: Practice and theory. In *Proceedings of the 2003 Conference on Designing for User Experiences (DUX '03)* (pp. 1–15). · Salminen, J., Guan, K., Jung, S.-G., & Jansen, B. J. (2021). A survey of 15 years of data-driven persona development. *International Journal of Human–Computer Interaction, 37*(18).
