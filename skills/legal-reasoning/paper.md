# Defeasible Subsumption with Graded Open Texture: An Explainable Legal-Reasoning Skill for Language-Model Assistants

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-02 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Legal questions are put to language-model assistants every day, and the answers are judged by a standard that prose rarely meets: a lawyer wants to see which norm was applied, which of its conditions each fact satisfies, which exception was considered, who bears the burden on each point, and what would change the outcome. This report presents a legal-reasoning skill that makes an assistant build that structure explicitly as a semantic reasoning graph. Norms are decomposed into elements and exceptions and applied by subsumption; rules that admit exceptions are applied defeasibly, with exceptions modelled as undercutters of the applying step; open-textured terms receive degrees of truth from stated standards, kept apart from the probability of disputed facts; interpretive arguments and conflict rules become attacks with priorities; and administrative acts are reviewed element by element, so that each defect is an independent attack on legality. Explanations are computed from the graph: the legal basis of each step, the facts that carry the conclusion, why the opposing position fails, and the smallest factual change that would reverse the answer. A worked case on the consumer right of withdrawal for personalised goods illustrates the method.

**Keywords:** legal reasoning; defeasible logic; argumentation; open texture; fuzzy logic; administrative law; explainable AI; large language models

---

## 1. Introduction

The difficulty with legal answers from language models is not that they are uninformed but that they are unaccountable. An answer may cite a provision that does not exist, apply a rule while forgetting its exception, or state a conclusion with a confidence that no lawyer would give it. Empirical studies have found legal hallucination to be frequent across tasks and models (Dahl et al., 2024), and the sanctions imposed on lawyers who filed briefs with fabricated citations in *Mata v. Avianca, Inc.* (S.D.N.Y. 2023) showed what is at stake when such output is trusted.

Legal analysis, however, has an unusually explicit structure that can be demanded of an assistant. A norm attaches a consequence to conditions; facts are tested against each condition; exceptions defeat the application of the norm rather than negate its conditions; interpretation chooses among readings for reasons; conflicts between norms are settled by recognised priorities; and every factual claim has a burden and a standard of proof. The skill described here turns this structure into the semantic reasoning graph of the framework report (Topal, 2026a) and makes the assistant's answer conditional on it.

## 2. Legal reasoning as defeasible subsumption

The classical picture of legal reasoning is the syllogism: a general norm as major premise, the facts of the case as minor premise, and the legal consequence as conclusion. The picture is right about the shape and wrong about the logic, because legal norms are defeasible. Hart (1949) observed that legal concepts are typically applied unless one of a list of defeating conditions is shown, and that this "unless" cannot be folded into the definition without distorting how the law is actually argued. Computational models of law made the same discovery when they tried to execute legislation (Sergot et al., 1986) and resolved it with defeasible and argument-based logics (Prakken & Sartor, 1996).

The skill follows this tradition. A norm is written as conditions and consequence with its exceptions, for example Distance(c) ∧ Consumer(b) ∧ within14(c) ∧ ¬Exception(c) → P(withdraw(b, c)), but it is applied in two kinds of step. Each condition is matched to the facts by a step of *subsumption*, which is deductive when the condition is crisp and the fact established. The norm itself is applied by a *defeasible* step whose premises are the satisfied conditions. Each exception is an objection that undercuts that step, supported in turn by its own rule and facts. The structure records what lawyers already distinguish: the claimant establishes the conditions, the other side raises the exception, and an exception that is not made out leaves the norm in force.

Burdens and standards of proof are recorded on the same structure. Each element may carry a node stating who must prove it and to what standard. The numbers that the graph attaches to disputed facts are probabilities; the skill treats the familiar standards (balance of probabilities, clear and convincing evidence, beyond reasonable doubt, the full conviction of the judge in many civil-law systems) only as heuristic thresholds for organising the analysis, and never as figures to put before a court.

## 3. Open texture as a degree

Many conditions of legal norms are vague: reasonable time, gross negligence, good faith, public interest, clearly personalised goods. Hart (1961) called this the open texture of law. The skill treats such a condition as a fuzzy predicate in the sense of Zadeh (1965): it applies to a case to a degree, and the degree is derived from a stated standard — a definition node giving the paradigm cases and the direction in which the degree falls — rather than from intuition. This separates two questions that legal prose tends to merge. Whether the watch was engraved at the buyer's request is a question of fact, with a probability. Whether an engraved watch is "clearly personalised" is a question of classification, with a degree. A dispute about the first calls for evidence; a dispute about the second calls for argument about the standard.

The degree enters the graph as the strength of the classifying step. Under the weakest-link semantics of the framework, a conclusion that depends on a borderline classification can be no stronger than the classification, which is the formal counterpart of the lawyer's warning that "everything turns on whether a court would regard this as …".

## 4. Interpretation, conflicts and precedent as attacks

Where a provision admits several readings, the skill sets them out as rival hypotheses and weighs them by the canonical arguments: grammatical, systematic, historical and teleological in the civil-law tradition; the literal, golden and mischief rules and the canons in common-law interpretation. Each argument supports one reading or attacks another, so that the chosen reading is visibly the one with the stronger arguments rather than the first one considered.

Conflicts between norms become attacks with priorities. Lex superior, lex specialis and lex posterior determine which of two conflicting applications defeats the other, with the classical qualification that a later general rule does not by itself displace an earlier special one. Reasoning from precedent is analogical: the ratio of the precedent, the shared material facts and the outcome are premises of an analogy step, and every relevant difference between the cases undercuts it, which is the graph form of distinguishing. This follows the case-based models of legal argument (Ashley, 1990) and their theory-construction extension (Bench-Capon & Sartor, 2003), and it gives the critical questions of the argumentation schemes for precedent and analogy (Walton et al., 2008) a definite place: each unanswered question is a candidate objection.

## 5. Administrative review as element-wise attack

Review of administrative action has a particularly clean structure in legal systems influenced by French administrative law. Turkish law, for instance, lists the grounds of annulment by the elements of the administrative act: competence (*yetki*), form and procedure (*şekil*), grounds (*sebep*), subject matter (*konu*) and purpose (*maksat*) (İdari Yargılama Usulü Kanunu, art. 2). In the graph the legality of the act is a claim supported by a presumption of legality, and each element is a separate place where it can be attacked: lack of competence, a breach of a procedural requirement such as the right to be heard, grounds that do not exist or do not justify the act, an effect the law does not allow, a misuse of power for a purpose other than the one the power serves. Because the attacks are independent, the conclusion that the act is unlawful is supported by the strongest of them under the default t-conorm, and the explanation can say which defect decides the case and whether any other would have sufficed.

Proportionality review fits the same pattern. The measure must pursue a legitimate aim, be suitable to it, be necessary in the sense that no less restrictive means would serve equally well, and be proportionate in the strict sense of a balance between the burden imposed and the gain (Alexy, 2002). The four stages are premises of one step; failure at any stage defeats the measure.

## 6. The skill

The skill asks the assistant to fix the frame before the analysis (jurisdiction and legal system, area of law, the date whose law applies, procedural posture and the decision sought) and then to work issue by issue: identify the norms with exact citations, verifying their current wording when a search tool is available and marking them unverified otherwise; decompose them into elements and exceptions; subsume the facts; interpret where the text is open; resolve conflicts; reason from precedent; address factual and legal causation where liability turns on it; and check defences, deadlines, jurisdiction and admissibility, which can decide a case before the merits. Each node carries a role (issue, norm, element, exception, interpretation, precedent, defence, burden, deadline), and each step a warrant. The skill tells the assistant never to invent statutes, articles or cases, to recommend a licensed lawyer when deadlines, money or criminal exposure are involved, and to present its output as legal information rather than advice.

## 7. A worked case: personalised goods

A consumer in an EU member state bought a watch online, had her initials engraved on it, received it ten days ago and wants to withdraw from the contract without giving a reason. Directive 2011/83/EU grants a fourteen-day right of withdrawal from distance contracts (art. 9(1)), running for sales from the day the consumer acquires physical possession (art. 9(2)(b)), and excludes goods made to the consumer's specifications or clearly personalised (art. 16(c)).

**Figure 1.** Reasoning graph of the case, rendered from `examples/graphs/legal-reasoning.json`.

<!-- BEGIN GENERATED: mermaid-legal-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Can she withdraw from the contract<br/>without giving a reason?"}
    R1[["<b>R1</b> A consumer may withdraw from a<br/>distance contract within 14 days<br/>without giving any reason"]]
    R2[["<b>R2</b> For sales contracts the period<br/>runs from the day the consumer<br/>acquires physical possession of<br/>the goods"]]
    R3[["<b>R3</b> The right of withdrawal does not<br/>apply to goods made to the<br/>consumer's specifications or<br/>clearly personalised"]]
    D1[\"<b>D1</b> Clearly personalised: μ = 1 for<br/>goods altered at the buyer's<br/>individual request so that they<br/>cannot be resold as they are …"\]
    F1["<b>F1</b> The watch was bought from a trader<br/>through an online shop (a distance<br/>contract)<br/><i>p 0.95</i>"]
    F2["<b>F2</b> The buyer acted for private<br/>purposes (a consumer)<br/><i>p 0.90</i>"]
    F3["<b>F3</b> She received the watch 10 days ago<br/><i>p 0.95</i>"]
    F4["<b>F4</b> The watch was engraved with her<br/>initials at her request<br/><i>p 0.95</i>"]
    I1(("Sub · v 0.95"))
    K1("<b>K1</b> She is within the 14-day<br/>withdrawal period<br/><i>v 0.95</i>")
    I2(("DMP · s 0.95 · v 0.10"))
    K2("<b>K2</b> She has a statutory right to<br/>withdraw<br/><i>v 0.10</i>")
    I3(("Sub · s 0.90 · v 0.90"))
    K3("<b>K3</b> The engraved watch is clearly<br/>personalised<br/><i>v 0.90</i>")
    I4(("MP · v 0.90"))
    X1[/"<b>X1</b> Art. 16(c) excludes the right for<br/>this watch<br/><i>v 0.90</i>"\]
    I5(("MP · v 0.90"))
    C1(["<b>C1</b> She cannot rely on the statutory<br/>right of withdrawal for the<br/>engraved watch<br/><i>v 0.90</i>"])
    G1("<b>G1</b> ? Is the watch defective? Remedies<br/>for lack of conformity apply<br/>independently of withdrawal<br/>(Directive (EU) 2019/771)")
    G2("<b>G2</b> ? The national provision<br/>transposing art. 16(c) and the<br/>seller's own return policy, which<br/>may be more generous")
    T1[\"<b>T1</b> Check the seller's return policy<br/>and, if the watch is faulty, claim<br/>repair or replacement"/]
    R2 --> I1
    F3 --> I1
    I1 ==> K1
    R1 --> I2
    F1 --> I2
    F2 --> I2
    K1 --> I2
    I2 ==> K2
    F4 --> I3
    D1 --> I3
    I3 ==> K3
    R3 --> I4
    K3 --> I4
    I4 ==> X1
    X1 -.->|undercuts| I2
    X1 --> I5
    I5 ==> C1
    C1 -.-|contradicts| K2
    G1 -->|separate remedy| C1
    G2 -->|could widen her options| C1
    T1 -->|next step| C1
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
    class R1,R2,R3 rule
    class D1 definition
    class F1,F2,F3,F4 fact
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3 claim
    class X1 objection
    class C1 conclusion
    class G1,G2 gap
    class T1 action
    linkStyle 14,17 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-legal-reasoning -->

The conditions of the general right are satisfied: the period computation is deductive and yields 0.95 from the certainty of the delivery date, and the defeasible application of art. 9 would be supported to 0.90 by the remaining conditions. The exception is established by a classification step of strength 0.9 — engraving at the buyer's request is a paradigm case of personalisation, but some engravings can be removed — followed by modus ponens from art. 16(c). The exception undercuts the general right, which falls to 0.10, and the conclusion that the consumer cannot rely on the statutory right is supported to 0.90. The crisp labelling agrees: the exception is IN, the application of the general right OUT, the conclusion IN.

The computed explanations are of the kind a lawyer would give. The attribution assigns the whole of the conclusion's support (0.90) to one fact, that the engraving was made at her request; the rules are held fixed as background. The counterfactual says that the conclusion would no longer be accepted if that fact became doubtful, below 0.5, which tells the consumer where a dispute would have to be fought. The contrast is with the general right, which the conclusion contradicts and the exception defeats. The graph keeps two further routes visible as gaps rather than burying them: the seller's own return policy may be more generous than the law, and remedies for lack of conformity under Directive (EU) 2019/771 do not depend on withdrawal at all.

## 8. Discussion

The value of the graph in legal work lies less in the numbers than in the places it creates. Every step has a stated legal basis, so a reader who disagrees can say exactly which subsumption, which interpretation or which priority they reject. Every exception has a place, so forgetting one becomes visible as a missing node rather than as a silently wrong conclusion. Every fact has a role, so the facts that matter are distinguished from those that merely appear in the narrative. And the counterfactual turns the analysis into advice about evidence: it names the fact that the other side would need to put in doubt.

## 9. Limitations

The skill provides legal information and analysis, not advice, and it cannot replace a lawyer's judgment about a jurisdiction's practice. Its degrees for open-textured terms are reasoned judgments, not predictions of how a court will rule, and its heuristic readings of standards of proof are not legal thresholds. Its knowledge of the law is only as current as the sources it can verify, which is why unverified authorities are marked as such. Whether graphs of this kind make legal answers more accurate or more useful to practitioners is an empirical question for future work; natural designs include comparisons on legal benchmarks with known answers and blind review of graph-based and prose analyses by practising lawyers.

## 10. Conclusion

Legal reasoning already distinguishes elements from exceptions, facts from classifications and readings from the reasons for them. Making an assistant represent these distinctions explicitly, and answer only what the representation supports, gives its answers the structure that legal readers expect and the explanations that they need: the basis of each step, the decisive facts, the defeated alternative and the change that would turn the case.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/legal-reasoning`; worked case in `examples/legal-reasoning.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Alexy, R. (2002). *A Theory of Constitutional Rights* (J. Rivers, Trans.). Oxford University Press.

Ashley, K. D. (1990). *Modeling Legal Argument: Reasoning with Cases and Hypotheticals*. MIT Press.

Bench-Capon, T., & Sartor, G. (2003). A model of legal reasoning with cases incorporating theories and values. *Artificial Intelligence, 150*(1–2), 97–143.

Dahl, M., Magesh, V., Suzgun, M., & Ho, D. E. (2024). Large legal fictions: Profiling legal hallucinations in large language models. *Journal of Legal Analysis, 16*(1).

Directive 2011/83/EU of the European Parliament and of the Council of 25 October 2011 on consumer rights. *Official Journal of the European Union*, L 304, 22.11.2011.

Directive (EU) 2019/771 of the European Parliament and of the Council of 20 May 2019 on certain aspects concerning contracts for the sale of goods. *Official Journal of the European Union*, L 136, 22.5.2019.

Hart, H. L. A. (1949). The ascription of responsibility and rights. *Proceedings of the Aristotelian Society, 49*, 171–194.

Hart, H. L. A. (1961). *The Concept of Law*. Clarendon Press.

İdari Yargılama Usulü Kanunu (Law on Administrative Procedure), Law No. 2577, Republic of Türkiye, art. 2.

*Mata v. Avianca, Inc.*, No. 22-cv-1461 (PKC) (S.D.N.Y. June 22, 2023).

Prakken, H., & Sartor, G. (1996). A dialectical model of assessing conflicting arguments in legal reasoning. *Artificial Intelligence and Law, 4*(3–4), 331–368.

Sergot, M. J., Sadri, F., Kowalski, R. A., Kriwaczek, F., Hammond, P., & Cory, H. T. (1986). The British Nationality Act as a logic program. *Communications of the ACM, 29*(5), 370–386.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Walton, D., Reed, C., & Macagno, F. (2008). *Argumentation Schemes*. Cambridge University Press.

Zadeh, L. A. (1965). Fuzzy sets. *Information and Control, 8*(3), 338–353.

## How to cite

```bibtex
@techreport{topal2026legal,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Defeasible Subsumption with Graded Open Texture: An Explainable Legal-Reasoning Skill for Language-Model Assistants},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-02},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
