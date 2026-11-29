# Bayes at the Bedside, Made Visible: A Semantic-Graph Skill for Explainable Clinical Reasoning

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-03 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Clinical questions combine three kinds of reasoning that are easy to confuse in prose: probabilistic updating of a differential diagnosis, causal and mechanistic explanation of findings, and decisions that weigh benefits against harms. Language-model assistants answer such questions with growing accuracy, but an accurate number without its derivation does little to protect the reader from the best-documented error in medical judgment, the neglect of base rates. This report presents a medical-reasoning skill that makes the assistant build the clinical argument as a semantic reasoning graph: a problem representation, a differential diagnosis as a group of hypotheses with setting-specific priors, findings as evidence with likelihood ratios, test and treatment thresholds, mechanisms as causal edges, evidence appraisal with GRADE, and explicit checks for cognitive bias. Safety is part of the design: warning signs of an emergency are answered first, the depth of the answer depends on whether a clinician or a layperson is asking, and doses are given only from verified sources. A worked example on a positive screening test shows how the graph makes the base rate, the transportability of test accuracy and the prior at which the conclusion would change explicit and computable.

**Keywords:** clinical reasoning; diagnostic test accuracy; Bayesian updating; likelihood ratio; base-rate neglect; explainable AI; large language models; patient safety

---

## 1. Why clinical answers need structure

Physicians and patients alike misread the results of diagnostic tests. Asked what a positive mammogram means for a woman in a low-prevalence screening population, many clinicians overestimate the probability of cancer several-fold, and presenting the same information as natural frequencies largely removes the error (Gigerenzer et al., 2007). The underlying fallacy — confusing the probability of a positive result given disease with the probability of disease given a positive result, and ignoring how rare the disease is — was described decades ago as a general feature of human judgment under uncertainty (Tversky & Kahneman, 1974).

Language models have reached high scores on medical licensing questions (Singhal et al., 2023), but a correct number is not the same thing as a correct understanding, and a fluent answer that skips its derivation leaves the reader no protection against the very error it may have avoided. Early medical expert systems already treated explanation as a requirement: MYCIN could answer "why?" and "how?" questions about its own chains of rules (Shortliffe, 1976). The skill described here restores that requirement in a modern form, using the semantic reasoning graph of the framework report (Topal, 2026a).

## 2. The clinical problem as a graph

**Problem representation.** Clinical reasoning begins by turning a narrative into a precise summary with semantic qualifiers — acute or chronic, unilateral or bilateral, constant or intermittent — which is what lets the clinician match the case against stored illness scripts (Bordage, 1994). In the graph this summary is a fact node, and it is what the differential must explain.

**Differential diagnosis.** The candidate diagnoses form one group of mutually exclusive hypotheses, each with a prior that should come from the prevalence in the right population and setting; primary care, the emergency department and a specialist clinic have different base rates for the same complaint. Conditions that are improbable but dangerous to miss are included deliberately, because the cost of excluding them is asymmetric.

**Evidence.** Each finding and test result is an evidence node with a likelihood ratio, or with a likelihood under each hypothesis. Post-test odds are pre-test odds times the likelihood ratio. Likelihood ratios above 10 or below 0.1 usually change management, those between 2 and 5 or 0.2 and 0.5 sometimes do, and those near 1 rarely do (Jaeschke et al., 1994); for pre-test probabilities between 10 % and 90 %, ratios of 2, 5 and 10 raise the probability by roughly 15, 30 and 45 percentage points (McGee, 2002). The graph checker multiplies ratios only with a warning, because findings that travel together are not conditionally independent and multiplying their ratios overstates certainty.

**Decisions.** The threshold model of Pauker and Kassirer (1980) gives the decision structure: below a testing threshold neither testing nor treatment is worthwhile, above a treatment threshold one treats, and in between one tests further. In the graph, the decision is a defeasible step whose premises are the posterior and the threshold rule, so that a change in either visibly changes the recommendation.

**Mechanism and evidence quality.** Pathophysiology is represented by causal edges, and the coherence of the leading hypothesis — does it explain every key finding, and which finding does not fit? — is an explicit check. Questions about treatments and causes are framed as PICO, rated with GRADE (Guyatt et al., 2008) and reported with absolute effects and numbers needed to treat, and etiological claims from observational data are weighed with the considerations of Hill (1965) and an explicit list of confounders.

**Bias.** Anchoring, premature closure, availability, confirmation bias and diagnostic momentum are the commonest cognitive sources of diagnostic error (Croskerry, 2003). The skill makes the countermeasures part of the method: an explicit "what else could this be?", a list of what does not fit, and the can't-miss conditions.

## 3. Safety by design

Three features distinguish the medical skill from the others. Warning signs of an emergency — chest pain with breathlessness or sweating, signs of stroke, severe breathing difficulty, anaphylaxis, heavy bleeding, a sudden severe headache, new confusion, thoughts of suicide — are answered first, with a direction to emergency services or a crisis line, before any analysis. The answer adapts to the reader: clinicians receive technical depth and numbers, patients and families receive the possibilities rather than a verdict, questions to ask and guidance on when to seek care. And doses, interactions and adjustments for pregnancy, renal or hepatic impairment and children are given only from an authoritative source looked up in the session; without one, the skill names what to check and whom to ask instead of a number.

## 4. A worked example

A screening test for disease D has sensitivity 90 % and specificity 95 %; one in a hundred people in the screened population has D; a person tests positive. How likely is D, and what should happen next?

**Figure 1.** Reasoning graph of the example, rendered from `examples/graphs/medical-reasoning.json`.

<!-- BEGIN GENERATED: mermaid-medical-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> How likely is D after a positive<br/>screen, and what next?"}
    F1["<b>F1</b> Prevalence of D in the screened<br/>population is 1 %"]
    F2["<b>F2</b> The test has sensitivity 90 % and<br/>specificity 95 %"]
    E1[/"<b>E1</b> This person's screening result is<br/>positive"/]
    A1>"<b>A1</b> The published accuracy holds in<br/>this setting and for this person<br/><i>p 0.90</i>"]
    D1[\"<b>D1</b> Positive likelihood ratio LR+ =<br/>sensitivity / (1 − specificity)"\]
    R1[["<b>R1</b> Bayes' theorem in odds form:<br/>post-test odds = pre-test odds ×<br/>LR"]]
    R2[["<b>R2</b> Between the testing and the<br/>treatment threshold, test further<br/>before treating"]]
    I1(("Calc · v 1.00"))
    K1("<b>K1</b> LR+ = 18<br/><i>v 1.00</i>")
    I2(("Calc · v 0.90"))
    C1(["<b>C1</b> After one positive result the<br/>probability of D is about 15 %<br/><i>v 0.90</i>"])
    I3(("DMP · s 0.90 · v 0.90"))
    C2(["<b>C2</b> Arrange a confirmatory diagnostic<br/>test before any diagnosis or<br/>treatment<br/><i>v 0.90</i>"])
    I0(("Stat · s 0.20 · v 0.00"))
    K2("<b>K2</b> The person has D with a<br/>probability of 90 %<br/><i>v 0.00</i>")
    X1[/"<b>X1</b> This confuses P(positive / D) with<br/>P(D / positive) and ignores the 1<br/>% base rate (base-rate fallacy)"\]
    H1{{"<b>H1</b> The person has D<br/><i>prior 0.01</i>"}}
    G1("<b>G1</b> ? Symptoms, family history or<br/>other risk factors would raise the<br/>prior and with it the post-test<br/>probability")
    T1[\"<b>T1</b> Explain the result in absolute<br/>numbers: of 100 people who test<br/>positive here, about 15 have D"/]
    F2 --> I1
    D1 --> I1
    I1 ==> K1
    F1 --> I2
    K1 --> I2
    R1 --> I2
    E1 --> I2
    A1 --> I2
    I2 ==> C1
    C1 --> I3
    R2 --> I3
    I3 ==> C2
    F2 --> I0
    I0 ==> K2
    X1 -.->|undercuts| I0
    K2 -.-|contradicts| C1
    E1 -->|for LR 18| H1
    H1 -->|quantified by| C1
    G1 -->|would change the prior| I2
    T1 -->|with| C2
    C1 -.->|answers| Q1
    C2 -.->|answers| Q1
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
    class F1,F2 fact
    class E1 evidence
    class A1 assumption
    class D1 definition
    class R1,R2 rule
    class I1,I2,I3,I0 inference
    class K1,K2 claim
    class C1,C2 conclusion
    class X1 objection
    class H1 hypothesis
    class G1 gap
    class T1 action
    linkStyle 14,15 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-medical-reasoning -->

The positive likelihood ratio is 0.90 / 0.05 = 18. With prior odds 0.01 / 0.99, the posterior odds are 0.182 and the posterior probability is 0.154; the checker computes the same value independently through the evidence edge into the hypothesis node. Both computations are deductive steps, and the conclusion that the probability is about 15 % is limited only by the assumption that the published accuracy holds for this person and setting (confidence 0.9), so it is supported to 0.90. The decision to arrange a confirmatory test is a defeasible step from that probability and the threshold rule, also supported to 0.90. The common misreading, that the person has D with probability 90 % because the test is 90 % sensitive, is represented as a rival claim; it is undercut by the objection that it confuses the two conditional probabilities and ignores the base rate, and its value is 0.

The computed explanations make the structure of the answer explicit. The attribution divides the support equally among the base rate, the test characteristics, the positive result and the transportability assumption, as a conjunction of essential premises should. The counterfactual analysis singles out the transportability assumption as the most fragile premise: a drop from 0.9 to below 0.5 would undermine the conclusion, a smaller change than for any other premise. And the threshold prior gives a sentence that is useful at the bedside: the same positive result would make D more likely than not only if the prior probability were at least 5.3 %, which is why symptoms, family history or other risk factors — recorded in the graph as an open gap — matter so much.

## 5. What the explanation adds

The arithmetic of this example is textbook material; what the graph adds is that each reason for the answer occupies a node that can be questioned. The base rate is not a remark in passing but a premise with a source. The assumption that published accuracy transfers to this person is visible, so it can be challenged in a population where the test performs differently. The rival interpretation is stated and defeated, which is the contrastive explanation people actually need when a test result frightens them. And the threshold prior converts an abstract dependence on base rates into a concrete statement of what kind of patient would make the answer different.

## 6. Limitations

The skill supports reasoning and education; it does not diagnose, prescribe or replace examination by a clinician, and it says so when the person is deciding what to do. Priors and likelihood ratios must come from the literature or be labelled as estimates, and the conditional-independence assumption behind multiplied ratios often fails in practice. The tempered likelihood used for uncertain evidence is a heuristic. Whether graph-based explanations improve the understanding of patients or the decisions of clinicians is untested; vignette studies comparing graph-based and prose explanations of the same answers, with measured comprehension and calibration, would be a natural first evaluation.

## 7. Conclusion

The central errors of clinical reasoning are structural: a base rate forgotten, a conditional probability inverted, an alternative not considered, a dependence between findings ignored. A representation that has a place for each of these elements, and explanations computed from it, address those errors at their source.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/medical-reasoning`; worked example in `examples/medical-reasoning.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Bordage, G. (1994). Elaborated knowledge: A key to successful diagnostic thinking. *Academic Medicine, 69*(11), 883–885.

Croskerry, P. (2003). The importance of cognitive errors in diagnosis and strategies to minimize them. *Academic Medicine, 78*(8), 775–780.

Gigerenzer, G., Gaissmaier, W., Kurz-Milcke, E., Schwartz, L. M., & Woloshin, S. (2007). Helping doctors and patients make sense of health statistics. *Psychological Science in the Public Interest, 8*(2), 53–96.

Guyatt, G. H., Oxman, A. D., Vist, G. E., Kunz, R., Falck-Ytter, Y., Alonso-Coello, P., & Schünemann, H. J. (2008). GRADE: An emerging consensus on rating quality of evidence and strength of recommendations. *BMJ, 336*(7650), 924–926.

Hill, A. B. (1965). The environment and disease: Association or causation? *Proceedings of the Royal Society of Medicine, 58*(5), 295–300.

Jaeschke, R., Guyatt, G. H., & Sackett, D. L. (1994). Users' guides to the medical literature. III. How to use an article about a diagnostic test. B. What are the results and will they help me in caring for my patients? *JAMA, 271*(9), 703–707.

McGee, S. (2002). Simplifying likelihood ratios. *Journal of General Internal Medicine, 17*(8), 646–649.

Pauker, S. G., & Kassirer, J. P. (1980). The threshold approach to clinical decision making. *New England Journal of Medicine, 302*(20), 1109–1117.

Shortliffe, E. H. (1976). *Computer-Based Medical Consultations: MYCIN*. Elsevier.

Singhal, K., Azizi, S., Tu, T., et al. (2023). Large language models encode clinical knowledge. *Nature, 620*, 172–180.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Tversky, A., & Kahneman, D. (1974). Judgment under uncertainty: Heuristics and biases. *Science, 185*(4157), 1124–1131.

## How to cite

```bibtex
@techreport{topal2026medical,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Bayes at the Bedside, Made Visible: A Semantic-Graph Skill for Explainable Clinical Reasoning},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-03},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
