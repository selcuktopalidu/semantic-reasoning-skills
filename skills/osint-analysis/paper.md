# Provenance, Independence and Competing Hypotheses: A Semantic-Graph Skill for Verifying Open-Source Information

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-09 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Verifying a viral claim, a photograph or a video from open sources is an exercise in reasoning under uncertainty with adversarial material: items are copied, recaptioned and manipulated, apparent corroboration is often the same report repeated, and the most vivid item is rarely the most diagnostic. This report presents an open-source intelligence skill that makes a language-model assistant carry out such verification as a semantic reasoning graph. Every item has a provenance record, and derivation between items is an explicit relation, so that circular reporting becomes visible and dependent items are not counted twice. Sources and information are graded separately, verification techniques are warranted steps, and the competing explanations of an item are analysed as a group of hypotheses in which each item of evidence has a likelihood under every hypothesis — a probabilistic reading of the Analysis of Competing Hypotheses that makes diagnosticity a computable quantity. Judgments are stated in calibrated estimative language with a separate confidence level, and ethical and legal limits, including a refusal to locate or profile private individuals, are part of the method. A worked case on a recycled flood photograph illustrates the approach.

**Keywords:** open-source intelligence; verification; provenance; analysis of competing hypotheses; estimative language; misinformation; explainable AI; large language models

---

## 1. Introduction

False stories travel farther and faster than true ones on social media (Vosoughi et al., 2018), and the forms of information disorder — misinformation, disinformation and malinformation — have become a subject of policy in their own right (Wardle & Derakhshan, 2017). Verification practice has matured in response. Journalists' handbooks describe how to establish the provenance, source, date, location and motivation behind an item (Silverman, 2014), and the Berkeley Protocol on Digital Open Source Investigations sets professional, methodological and ethical standards for investigations whose results may reach a court (Human Rights Center & OHCHR, 2022). Intelligence analysis contributes the discipline of structured techniques, of which the Analysis of Competing Hypotheses is the best known (Heuer, 1999; Heuer & Pherson, 2015), and of calibrated estimative language (Kent, 1964; Office of the Director of National Intelligence, 2015).

People now ask language-model assistants whether something they have seen online is true. An assistant that answers from the plausibility of the story, or counts repetitions as corroboration, reproduces the very errors that verification practice was developed to prevent. The skill described here builds that practice into the semantic reasoning graph of the framework report (Topal, 2026a).

## 2. Provenance and independence as structure

Every item in the graph — a post, an article, an image, a video, a document — carries a provenance record: where it was found, the account or outlet, the times of the event, the posting and the capture, an archived copy, a hash for downloaded media, and the method of discovery. Derivation between items is an explicit relation: a repost is derived from the post it copies, an article from the press release it rewrites. Two items that support the same claim but share an origin are one line of evidence, and the checker warns when an argument treats them as two. This turns the detection of circular reporting from a matter of vigilance into a property of the graph.

Sources and information are graded on the two independent scales of the Admiralty system — the reliability of the source and the credibility of the item — and the grades are kept as tags. They enter the numerical analysis only through a stated mapping, because a reliable source can pass on a doubtful report and an unknown source can provide something confirmed elsewhere.

## 3. Verification as warranted steps

The techniques of verification become steps with warrants. A search for the first appearance of an image, by reverse image search across several engines, establishes or refutes the claimed date. Geolocation matches persistent features — skylines, terrain, road layouts, signage — to maps and satellite imagery, and is accepted only when several independent features agree. Chronolocation uses the sun's azimuth and elevation, inferred from shadows, together with weather archives and datable events, to bound the time. Checks for manipulation and for synthetic media complete the set, with the explicit caution that automated detectors of generated imagery are unreliable and count only as weak evidence. Each technique's warrant states what it can and cannot show; a geolocation, for instance, shows where an image was taken, not when.

## 4. Competing hypotheses as a probabilistic group

The Analysis of Competing Hypotheses asks the analyst to list all reasonable explanations, to assess each item of evidence against every hypothesis, to focus on the diagnostic items — those consistent with one hypothesis and inconsistent with others — and to reject hypotheses by the evidence against them rather than to accumulate support for a favourite (Heuer, 1999). Its matrix of consistent and inconsistent cells has a natural probabilistic refinement, in line with the case for applying decision science to intelligence analysis (Dhami et al., 2015). In the skill each hypothesis is a node in one group with a prior, and each item of evidence has a likelihood under every hypothesis: how probable this item would be if that hypothesis were true. The posterior follows by normalisation, and the diagnosticity of an item with respect to two hypotheses is simply the ratio of its likelihoods under them. An item whose likelihoods are equal across all hypotheses has ratio one and no diagnostic value, however striking it is.

Judgments are stated with the estimative terms and probability ranges of Intelligence Community Directive 203 — for example "very likely" for 80–95 % and "almost certain" for 95–99 % — and confidence is stated separately, because it concerns the basis of the judgment (the quality, independence and consistency of sources) rather than the event.

## 5. Ethics by design

Open-source methods can be turned against people. The skill works only for legitimate purposes such as journalism, research, safety, the accountability of public actors and due diligence on organisations. It does not identify, locate, track or profile private individuals, and it does not compile addresses, contact details, family members or routines. It uses only lawfully accessible sources, without intrusion, stolen credentials or pretexting, collects the minimum personal data, and weighs the harm of amplifying unverified or graphic material. A request that targets a private person is declined in that respect, with an offer of what is legitimate.

## 6. A worked case: a recycled flood photograph

A photograph shared widely yesterday claims to show flooding in City X this week. (Places and accounts are placeholders.)

**Figure 1.** Reasoning graph of the assessment, rendered from `examples/graphs/osint-analysis.json`.

<!-- BEGIN GENERATED: mermaid-osint-analysis -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Does the photo show flooding in<br/>City X this week?"}
    S1[("<b>S1</b> Viral post by account A, shared<br/>about 40,000 times")]
    S2[("<b>S2</b> News article on floods in Country<br/>Y containing the same photo")]
    E1[/"<b>E1</b> Reverse image search finds the<br/>identical photo in the Country Y<br/>article, archived in 2019<br/><i>p 0.95</i>"/]
    E2[/"<b>E2</b> Street signs in the photo are in a<br/>language not used in City X<br/><i>p 0.80</i>"/]
    E3[/"<b>E3</b> City X's weather service recorded<br/>no heavy rain this week<br/><i>p 0.85</i>"/]
    E4[/"<b>E4</b> Reposts by outlets B and C repeat<br/>the City X claim, all citing the<br/>viral post"/]
    H1{{"<b>H1</b> The photo shows City X this week<br/><i>prior 0.40</i>"}}
    H2{{"<b>H2</b> The photo is older and from<br/>elsewhere, recirculated with a<br/>false caption<br/><i>prior 0.40</i>"}}
    H3{{"<b>H3</b> The photo was recently manipulated<br/>or generated<br/><i>prior 0.20</i>"}}
    R1[["<b>R1</b> ICD 203: a probability of 95–99 %<br/>is expressed as 'almost certain'"]]
    I1(("Bayes · s 0.90 · v 0.90"))
    C1(["<b>C1</b> The claim is false: the photo is<br/>almost certainly an older image<br/>from Country Y, recirculated with<br/>a false caption<br/><i>v 0.90</i>"])
    G1("<b>G1</b> ? The original photographer and<br/>the exact location in Country Y<br/>are not yet identified")
    T1[\"<b>T1</b> Reply with the 2019 article and<br/>its archive link; ask platforms to<br/>add context"/]
    E1 -.->|derived from| S2
    E4 -.->|derived from| S1
    E1 -.->|against| H1
    E1 -->|for| H2
    E1 -.->|against| H3
    E2 -.->|against| H1
    E2 -->|for| H2
    E2 -->|for| H3
    E3 -.->|against| H1
    E3 -->|for| H2
    E3 -->|for| H3
    E4 -->|for| H1
    E4 -->|for| H2
    E4 -->|for| H3
    H2 --> I1
    I1 ==> C1
    G1 -->|still open| C1
    T1 -->|next step| C1
    R1 -->|verbal scale| C1
    C1 -.->|answers| Q1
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
    class S1,S2 source
    class E1,E2,E3,E4 evidence
    class H1,H2,H3 hypothesis
    class R1 rule
    class I1 inference
    class C1 conclusion
    class G1 gap
    class T1 action
    linkStyle 2,4,5,8 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-osint-analysis -->

Three hypotheses are considered: the photograph shows City X this week (prior 0.4); it is an older image from elsewhere recirculated with a false caption (0.4); it was manipulated or generated recently (0.2). Four items of evidence are assessed against all three. A reverse image search finds the identical photograph in a news article about floods in Country Y, archived in 2019 (likelihoods 0.02, 0.9 and 0.05). The street signs are in a language not used in City X (0.1, 0.8, 0.6). City X's weather service recorded no heavy rain this week (0.1, 0.9, 0.9). Reposts by two outlets repeat the City X claim, but all cite the viral post, and they are as likely under one hypothesis as under another (0.9 each); their provenance edge to the viral post records that they are not independent confirmation.

The posteriors are 0.001, 0.974 and 0.025. The judgment that the photograph is almost certainly an older image from Country Y follows by a step of strength 0.9, which keeps the conclusion's support at 0.90 rather than at the posterior and leaves room for the residual possibility of deception. The contrastive explanation is quantitative: the archived copy favours the recycled-image hypothesis over the claim by a factor of 45 and over manipulation by a factor of 18, the signage by factors of 8 and 1.3, the weather record by a factor of 9 over the claim, and the reposts by a factor of 1. The attribution shows the archived copy contributing most of the increase over the prior (0.33 of 0.50), and the counterfactual analysis finds that no single item, changed on its own, would overturn the judgment, because three independent lines of evidence point the same way. The photographer and the exact location in Country Y remain open and are recorded as a gap.

## 7. Limitations

Likelihoods are analysts' judgments and can be miscalibrated; multiplying them assumes conditional independence, which the provenance structure helps to check but cannot guarantee. Adversaries can fabricate apparently independent evidence, and the absence of an earlier copy of an image proves little. Calibrated language communicates a judgment; it does not make the judgment correct. The skill's value for verification work is an empirical question; exercises with known ground truth, comparing assessments made with and without the structured graph, would be a natural evaluation.

## 8. Conclusion

The core disciplines of verification — provenance, independence, diagnosticity and calibrated language — are structural, and a reasoning graph gives each of them a place. With competing hypotheses expressed as likelihoods, the questions a reader asks of a verdict — what decided it, why not the alternative, and how robust it is — have computed answers, and the ethical limits of the work are part of the method rather than an afterthought.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/osint-analysis`; worked case in `examples/osint-analysis.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Dhami, M. K., Mandel, D. R., Mellers, B. A., & Tetlock, P. E. (2015). Improving intelligence analysis with decision science. *Perspectives on Psychological Science, 10*(6), 753–757.

Heuer, R. J., Jr. (1999). *Psychology of Intelligence Analysis*. Center for the Study of Intelligence, Central Intelligence Agency.

Heuer, R. J., Jr., & Pherson, R. H. (2015). *Structured Analytic Techniques for Intelligence Analysis* (2nd ed.). CQ Press.

Human Rights Center, University of California, Berkeley, School of Law, & Office of the United Nations High Commissioner for Human Rights. (2022). *Berkeley Protocol on Digital Open Source Investigations*. United Nations.

Kent, S. (1964). Words of estimative probability. *Studies in Intelligence, 8*(4), 49–65.

Office of the Director of National Intelligence. (2015). *Intelligence Community Directive 203: Analytic Standards*.

Silverman, C. (Ed.). (2014). *Verification Handbook*. European Journalism Centre.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Vosoughi, S., Roy, D., & Aral, S. (2018). The spread of true and false news online. *Science, 359*(6380), 1146–1151.

Wardle, C., & Derakhshan, H. (2017). *Information Disorder: Toward an Interdisciplinary Framework for Research and Policymaking* (Council of Europe report DGI(2017)09). Council of Europe.

## How to cite

```bibtex
@techreport{topal2026osint,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Provenance, Independence and Competing Hypotheses: A Semantic-Graph Skill for Verifying Open-Source Information},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-09},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
