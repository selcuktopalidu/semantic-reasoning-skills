# Rights, Limits and Proportionality as an Argument Graph: An Explainable Skill for Public-Law Reasoning

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-15 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Most rights cases are about limits. The question is rarely whether a right exists but whether a measure that restricts it has a legal basis, pursues a legitimate aim and is proportionate. The proportionality test answers that question in a fixed sequence, and its final stage, balancing, is often criticised as the place where judgement hides. This report presents an open Agent Skill for constitutional and human-rights reasoning that keeps the sequence visible. Each stage becomes a step in a semantic reasoning graph, with its own rule and its own evidence. Less restrictive alternatives are evidence that the necessity stage must answer. Balancing is computed with Alexy's weight formula from intensities and reliabilities written down as an explicit assumption, so a reader who disagrees has something specific to dispute. Turkish constitutional law and the European Convention on Human Rights form the main frame, with notes on German, United States and United Kingdom review. In the worked case, a hypothetical blanket ban on demonstrations near hospitals passes the first two stages and fails necessity and balancing; the graph shows which judgements carry that result and how far each would have to move to change it.

**Keywords:** proportionality; constitutional rights; European Convention on Human Rights; freedom of assembly; balancing; weight formula; argumentation; explainable AI; large language models

---

## 1. Introduction

Ask a language-model assistant whether a restriction on a fundamental right is lawful and the answer usually takes the form of considerations on each side, followed by a verdict whose connection to them is left unstated. That is a poor fit for the way courts actually decide such questions. Since the second half of the twentieth century, proportionality has spread from German administrative law to constitutional courts and human-rights tribunals across much of the world (Stone Sweet & Mathews, 2008; Barak, 2012). Its point is precisely to impose an order on the considerations: first the legal basis, then the aim, then whether the measure serves the aim, whether a milder measure would do, and only last whether the gain is worth the cost.

The skill described here treats that order as the skeleton of an argument graph (Topal, 2026a). It builds on the general legal-reasoning skill of the same collection (Topal, 2026b), which handles subsumption, open texture and conflicts between norms, and on a companion skill for the review of administrative acts (Topal, 2026c). What it adds is a structure for limitation clauses and for balancing, together with a discipline about where the judgements go. Facts about the measure and its effects are evidence. The legal tests are rules. The weights used in balancing are assumptions, set apart from both so that they can be argued about openly.

## 2. The anatomy of a limitation argument

A limitation argument has a fixed cast. There is a right, with its scope; a measure that interferes with it; a limitation clause that says on what conditions interference is allowed; and a body that will review the measure. In Turkish law, Art. 13 of the Constitution allows fundamental rights to be restricted only by law, for the reasons given in the article that protects the right, without touching their essence and in conformity with the principle of proportionality. The article protecting the right then lists those reasons. For assembly, Art. 34 lists national security, public order, the prevention of crime, public health and morals, and the rights and freedoms of others. Art. 90(5) gives international human-rights treaties priority over conflicting statutes, which brings the European Convention on Human Rights directly into domestic review. Since 2012, individuals can apply to the Constitutional Court once ordinary remedies are exhausted (Art. 148).

The Convention's own limitation clauses follow the same pattern. Under Art. 11(2), a restriction on assembly must be prescribed by law, pursue one of the listed aims and be necessary in a democratic society. The European Court reads necessity as a pressing social need, met by reasons that are relevant and sufficient and by means proportionate to the aim, within a margin of appreciation that varies with the right and the context (*Kudrevičius and Others v. Lithuania* [GC], 2015). The Charter of Fundamental Rights of the European Union states the general version in Art. 52(1).

Two features of this structure matter for the graph. First, some rights cannot be balanced at all. The prohibition of torture is absolute, and both the Convention (Art. 15) and the Turkish Constitution (Art. 15) list rights that cannot be suspended even in an emergency. The skill represents such rights as strict rules: no weight, however large, can enter a balance against them. Second, the essence guarantee in Art. 13, like Art. 19(2) of the German Basic Law, is a separate test, not the last step of balancing. A measure that empties a right of content fails whatever its benefits.

## 3. Proportionality as a sequence of steps

Table 1 shows how each stage of the test becomes part of the graph.

**Table 1.** Stages of the proportionality test and their form in the graph.

| stage | question | rule node | what feeds the step | step type |
|---|---|---|---|---|
| legal basis | Is the measure laid down by an accessible, foreseeable law? | the limitation clause | the measure's text and its publication | subsumption |
| legitimate aim | Does it pursue a purpose the clause lists? | the list of aims | the stated purpose, and any evidence of a different one | subsumption |
| suitability | Does it serve that purpose at all? | rational connection | evidence of the measure's effect | default, with a strength |
| necessity | Would a less restrictive means serve the purpose almost as well? | the necessity test | alternatives as evidence nodes; the record of whether they were considered | default; each untested alternative is an objection |
| balancing | Is the gain for the purpose worth the loss to the right? | the balancing test | intensities, abstract weights and reliabilities, held in one assumption node | computation on the assumption |
| essence | Is anything left of the right? | the essence guarantee | the measure's reach in time, place and persons | subsumption |

The first two stages are classification and rarely decide a case, though a measure that rests on a vague decree, or that pursues an aim the clause does not list, fails there. Suitability is a default: measures usually serve their stated aim to some degree. Necessity is where blanket measures fail most often, and the graph forces the question to be asked concretely. Each alternative the measure's defenders have not shown to be inadequate stands as evidence, and the step concluding that the measure is necessary must answer every one of them.

Balancing is the stage critics fear. Habermas (1996) argued that weighing rights against goals strips rights of their special force, and Tsakyrakis (2009) called proportionality an assault on human rights because it turns questions of principle into questions of quantity. The skill does not settle that debate. It adopts the more modest position that, if a court is going to balance, the elements of its judgement should be visible. Alexy's weight formula supplies the bookkeeping (Alexy, 2002, 2003). For a right *i* and a competing principle *j*,

W(i, j) = (I(i) · W(i) · R(i)) / (I(j) · W(j) · R(j)),

where I is the intensity of interference with *i* or the importance of satisfying *j* in the concrete case, W the abstract weight of each principle, and R the reliability of the empirical premises about each. On Alexy's triadic scale, light, moderate and serious are 1, 2 and 4, and reliabilities of certain, plausible and not evidently false are 1, ½ and ¼. A value above 1 favours the right. The skill writes the six inputs into one assumption node and computes W in a deduction step. The formula does not claim that rights have numerical weights. It records which judgements were made, in a form that shows which of them the result depends on. Sartor (2010) gives a related formal treatment of teleological reasoning and proportionality in AI and law.

Other systems fit the same pattern with different rules. The United Kingdom Supreme Court's four questions in *Bank Mellat v HM Treasury (No 2)* (2013) track the European stages closely. United States courts do not use proportionality by name, but the tiers of scrutiny ask related questions with different presumptions. Time, place and manner restrictions on speech must be content-neutral, narrowly tailored to a significant government interest and leave open ample alternative channels (*Ward v. Rock Against Racism*, 1989). A fixed buffer zone around reproductive-health clinics failed narrow tailoring because the state had not shown that less intrusive tools would fail (*McCullen v. Coakley*, 2014). In the graph these doctrines are different rule nodes; the step types and the role of alternatives stay the same.

## 4. A worked case

A hypothetical Act bans every meeting and demonstration march within one kilometre of any hospital, at all hours and without exception. In the city studied, the zones around its fourteen hospitals cover nine of its ten central squares, a fact taken from the municipal map and held with probability 0.9. Figure 1 shows the graph the skill builds.

**Figure 1.** Reasoning graph of the case, generated from `examples/graphs/public-law-reasoning.json`.

<!-- BEGIN GENERATED: mermaid-public-law-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is a blanket ban on demonstrations<br/>within 1 km of hospitals<br/>compatible with the right of<br/>assembly?"}
    F1["<b>F1</b> The Act bans every meeting and<br/>demonstration march within 1 km of<br/>any hospital, at all hours, with<br/>no exceptions"]
    F2[/"<b>F2</b> In the city studied, the 1 km<br/>zones around its 14 hospitals<br/>cover 9 of its 10 central squares<br/>(municipal map)<br/><i>p 0.90</i>"/]
    R1[["<b>R1</b> Constitution Art. 34: everyone may<br/>hold unarmed and peaceful meetings<br/>and marches without prior<br/>permission; restrictions only by …"]]
    R2[["<b>R2</b> Constitution Art. 13 and ECHR Art.<br/>11(2): restrictions must have a<br/>legal basis and a legitimate aim,<br/>leave the essence intact and be …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> The ban has a legal basis and<br/>pursues listed aims (patients'<br/>health, the rights of others)<br/><i>v 1.00</i>")
    I2(("DMP · s 0.90 · v 0.90"))
    K2("<b>K2</b> The ban is suitable to serve those<br/>aims<br/><i>v 0.90</i>")
    R3[["<b>R3</b> Necessity: a restriction fails if<br/>a less restrictive means would<br/>serve the aim almost as well;<br/>blanket location bans need …"]]
    E1[/"<b>E1</b> Targeted means are available:<br/>noise limits near wards, clear<br/>ambulance routes, and time and<br/>place conditions on individual …<br/><i>p 0.90</i>"/]
    I3(("DMP · s 0.85 · v 0.85"))
    K3("<b>K3</b> The blanket ban is not necessary:<br/>targeted conditions would protect<br/>patients almost as well<br/><i>v 0.85</i>")
    A1>"<b>A1</b> Weights on Alexy's scale:<br/>interference with assembly serious<br/>(4), since the ban covers most<br/>central squares at all hours …"]
    I4(("Calc · v 0.90"))
    K4("<b>K4</b> Balancing favours the right of<br/>assembly (W = 8)<br/><i>v 0.90</i>")
    I5(("MP · v 0.85"))
    I6(("MP · v 0.90"))
    C1(["<b>C1</b> The blanket ban is likely<br/>incompatible with Arts. 34 and 13<br/>of the Constitution and Art. 11<br/>ECHR: it has a legal basis and a …<br/><i>v 0.75</i>"])
    X1[/"<b>X1</b> Patients' lives and health<br/>outweigh assembly; only an<br/>absolute ban guarantees quiet<br/>around hospitals<br/><i>μ 0.40</i>"\]
    G1("<b>G1</b> ? The legislative record: whether<br/>Parliament considered targeted<br/>alternatives and why it rejected<br/>them")
    T1[\"<b>T1</b> Replace the blanket ban with<br/>targeted conditions: noise limits<br/>near wards, clear ambulance<br/>routes, case-by-case conditions …"/]
    F1 --> I1
    R1 --> I1
    I1 ==> K1
    F1 --> I2
    I2 ==> K2
    F1 --> I3
    E1 --> I3
    R3 --> I3
    I3 ==> K3
    F1 --> I4
    F2 --> I4
    A1 --> I4
    I4 ==> K4
    K3 --> I5
    R2 --> I5
    I5 ==> C1
    K4 --> I6
    R2 --> I6
    I6 ==> C1
    K1 -->|stage passed| C1
    K2 -->|stage passed| C1
    X1 -.->|attacks| C1
    E1 -.->|attacks 0.75| X1
    G1 -->|would test| I3
    T1 -->|remedies| C1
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
    class F1 fact
    class F2,E1 evidence
    class R1,R2,R3 rule
    class I1,I2,I3,I4,I5,I6 inference
    class K1,K2,K3,K4 claim
    class A1 assumption
    class C1 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 21,22 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-public-law-reasoning -->

The measure clears the first two stages: it is an Act of Parliament, and it pursues aims Art. 34 lists, the protection of patients' health and of the rights of others. It is suitable, since keeping crowds away from wards does reduce disturbance, but suitability is a default, so the step carries strength 0.9. The case turns on necessity. Noise limits near wards, clear ambulance routes, and time and place conditions on individual events, with reasons and judicial review, would protect patients almost as well while leaving most of the city's public space open. The necessity rule cites *Lashmankin and Others v. Russia* (2017), in which the European Court found blanket bans on public events at certain locations not necessary in a democratic society. The step concluding that the ban is not necessary has strength 0.85, because the legislative record, which might show why Parliament rejected targeted rules, is missing and is drawn as a gap.

Balancing is computed. The interference with assembly is rated serious (4), because the ban removes most central squares at all hours. The additional protection a blanket ban gives patients, over and above targeted conditions, is rated light (1) and only plausible (reliability ½). The abstract weights of the two principles are taken as equal. The formula then gives W = (4 · 1 · 1) / (1 · 1 · ½) = 8, well above 1.

The objection that patients' lives and health outweigh assembly is part of the graph, held at truth 0.4 and attacked by the evidence of alternatives with weight 0.75. The attack is partial because the alternatives show that a blanket ban adds little, not that it adds nothing. The conclusion, that the ban is likely incompatible with Arts. 34 and 13 of the Constitution and Art. 11 of the Convention, reaches 0.75 and is accepted under grounded semantics.

## 5. What the graph adds

The first gain is a separation of disagreements. Someone who thinks the ban is lawful must now say where the argument goes wrong. They might think the alternatives would not protect patients adequately, which is an empirical claim about the evidence node. They might rate the gain for patients higher, which is a claim about the assumption node. Or they might give health a greater abstract weight than assembly, which is a claim of principle. Each disagreement has a place, and each place has a test.

The second gain is sensitivity. Because the inputs are explicit, it is easy to see what would reverse the balance. Hold the rating of the interference with assembly fixed. With equal abstract weights, no rating of the patients' gain on the triadic scale can then push W below 1: even a serious and certain gain gives a tie. The result changes only if health is also given a greater abstract weight than assembly, for instance twice as great, together with a serious and certain gain from the blanket ban, which gives W = ½. That is a demanding combination of judgements, and the graph shows a reader exactly what they would have to accept to reach the opposite conclusion. The necessity finding, which decides the case on its own, does not depend on the formula at all.

The third gain is a check on the conclusion's status. The checker tests whether every objection has been answered and computes the conclusion's grounded status, so an argument that ignores the strongest point against it is flagged before it reaches the reader.

## 6. Limitations

The skill structures reasoning; it does not decide cases and gives no legal advice. Its outputs depend on the law in force at the date of the measure, which changes, and on the reviewing body's case law, which the skill cites but cannot keep current. The weights in balancing remain judgements. Making them explicit is a gain in transparency, not a proof that they are right, and different reviewers will reasonably choose differently. Margin-of-appreciation reasoning, which turns on the relation between an international court and national authorities, fits the graph only roughly: it changes how much deference the review shows rather than adding a premise. The skill has not been evaluated empirically. Natural tests would compare its stage-by-stage analyses with the reasoning of decided cases, and would ask whether readers given the graph locate the decisive judgement more accurately than readers given a conventional memorandum.

## 7. Conclusion

Proportionality is already a procedure. Writing it as a graph keeps the procedure honest: each stage is answered separately, alternatives cannot be passed over in silence, and the judgements that balancing requires are written where they can be seen and contested.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/public-law-reasoning`; worked case in `examples/public-law-reasoning.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Alexy, R. (2002). *A Theory of Constitutional Rights* (J. Rivers, Trans.). Oxford University Press.

Alexy, R. (2003). On balancing and subsumption: A structural comparison. *Ratio Juris, 16*(4), 433–449.

*Bank Mellat v HM Treasury (No 2)* [2013] UKSC 39.

Barak, A. (2012). *Proportionality: Constitutional Rights and Their Limitations*. Cambridge University Press.

Habermas, J. (1996). *Between Facts and Norms* (W. Rehg, Trans.). MIT Press.

*Kudrevičius and Others v. Lithuania* [GC], no. 37553/05, ECHR 2015.

*Lashmankin and Others v. Russia*, nos. 57818/09 and 14 others, 7 February 2017.

*McCullen v. Coakley*, 573 U.S. 464 (2014).

Sartor, G. (2010). Doing justice to rights and values: Teleological reasoning and proportionality. *Artificial Intelligence and Law, 18*(2), 175–215.

Stone Sweet, A., & Mathews, J. (2008). Proportionality balancing and global constitutionalism. *Columbia Journal of Transnational Law, 47*, 72–164.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Topal, S. (2026b). *Defeasible Subsumption with Graded Open Texture: An Explainable Legal-Reasoning Skill for Language-Model Assistants* (Technical Report SRS-2026-02). İzmir Demokrasi University.

Topal, S. (2026c). *Competence, Form, Cause, Subject and Purpose: An Explainable Skill for Reviewing Administrative Acts* (Technical Report SRS-2026-16). İzmir Demokrasi University.

Tsakyrakis, S. (2009). Proportionality: An assault on human rights? *International Journal of Constitutional Law, 7*(3), 468–493.

*Ward v. Rock Against Racism*, 491 U.S. 781 (1989).

## How to cite

```bibtex
@techreport{topal2026publiclaw,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Rights, Limits and Proportionality as an Argument Graph: An Explainable Skill for Public-Law Reasoning},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-15},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
