# Conditions, Maxims and Qiyas as a Graph: An Explainable Skill for Sharia-Compliance Reasoning in Islamic Finance

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-05 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Whether a financial product is Sharia-compliant is decided by conditions — who owns the asset and when, who bears its risk, what is exchanged for what and at which time — and by a jurisprudential method for extending rulings to new cases, applied by authorities who sometimes disagree. This report presents a reasoning skill that makes a language-model assistant analyse such questions as a semantic reasoning graph. The economic substance of a transaction is described before any label is accepted; the transaction is mapped to nominate contracts whose essential conditions are checked one by one; the prohibitions of riba, gharar and maysir act as constraints; legal maxims and the default permissibility of transactions are represented as defeasible rules; analogy (qiyas) is a defeasible step built from the original case, the new case, the effective cause and the ruling, which relevant differences undercut; and the positions of standard-setters, fiqh academies, Sharia boards and schools are represented as positions with their holders rather than resolved by fiat. A worked case on a car-finance product labelled murabaha shows two independent defects, a recognised difference of views that does not save the product, and remedies, with explanations computed from the graph. The skill explains the reasoning of recognised authorities; it does not issue fatwas.

**Keywords:** Islamic finance; Sharia compliance; usul al-fiqh; qiyas; legal maxims; defeasible reasoning; argumentation; explainable AI

---

## 1. Introduction

Questions about the permissibility of financial products are asked by individuals choosing a home loan, by participation banks designing products and by investors screening shares. The answers matter to people's religious lives as well as to their finances, and they are sensitive to detail: the same economic outcome can be permissible or not depending on whether the financier owned the asset before selling it, and recognised authorities do not always agree on where the line runs.

An assistant answering such questions faces two temptations that the skill is designed to resist. The first is to answer from the label — a product called murabaha must be a murabaha — instead of from the conditions. The second is to speak with an authority it does not have, as if it were issuing a ruling, sometimes on the basis of standards or reports it cannot actually identify. The semantic reasoning graph of the framework report (Topal, 2026a) gives a structure in which the substance of the transaction, the conditions it must meet, the sources of each rule and the positions of the authorities are all explicit.

## 2. Usul al-fiqh as a reasoning architecture

Islamic jurisprudence has a highly developed theory of legal reasoning (Hallaq, 1997; Kamali, 2003), and much of it maps naturally onto the graph. The primary sources — the Qur'an and the Sunnah — and documented consensus (ijma) provide rules; analogy (qiyas) extends their rulings to new cases; and secondary methods such as juristic preference, public interest, custom and the blocking of means are recognised to different degrees by the schools.

In transactions the default is permissibility unless a proof of prohibition is shown. In the graph this default is a defeasible rule, and every applicable prohibition undercuts its application. Qiyas has a precise structure: an original case with a known ruling (asl), a new case (far'), the ruling (hukm) and the effective cause ('illa), which must be apparent, consistent and relevant to the ruling. The graph represents it as a defeasible analogy step whose premises are the original case, its ruling and the claim that the effective cause is present in the new case, and whose undercutters are the relevant differences. The purposive arguments of the maqasid tradition, which Auda (2008) has described explicitly as a systems approach to Islamic law, enter as supports or attacks on a reading, and the maxims (qawa'id fiqhiyya) — among them that gain accompanies liability for loss and that entitlement to yield follows liability for the asset — are general rules with exceptions, hence defeasible rules in the graph.

Two scales of evaluation are kept apart. The scale of obligation (obligatory, recommended, permissible, disliked, forbidden) answers what a person may do; the scale of validity (valid, and for the Hanafis defective as distinct from void) answers what effects a contract has. The degrees in the graph express how far a condition is met, or how confident the analysis is that it is met, and never a "degree of permissibility".

## 3. Substance, conditions and prohibitions

The skill begins with the economic substance of a transaction: the cash flows, who owns what and when, who bears which risk, and the timing of every exchange. Only then is the transaction mapped to nominate contracts — murabaha, ijara, musharaka, mudaraba, salam, istisna', wakala, sukuk, takaful, tawarruq — each with its essential conditions as rule nodes, drawn from recognised standards such as those of AAOIFI. Combinations of contracts are checked for the conditionality that turns them into prohibited structures.

The prohibitions act as constraints. Riba covers any stipulated increase on a loan or debt in return for time (Qur'an 2:275 and the consensus of jurists) and exchanges of ribawi items without equality or immediate delivery, as set out in the hadith of the six commodities (Sahih Muslim). Gharar, uncertainty in the essential terms of an exchange, is a vague predicate in the precise sense of fuzzy logic: minor uncertainty is tolerated and excessive uncertainty invalidates, and the commonly stated conditions — an exchange contract, excessive rather than minor uncertainty, in the essential object, without recognised need (al-Darir, 1997) — give a principled way to assign its degree. Maysir, wagering, completes the set.

## 4. Representing disagreement

Recognised authorities sometimes differ, and an honest analysis says so. The skill represents a differing position as an objection whose holder is named, and requires the analysis either to answer it on the facts of the case or to present the disagreement without declaring a winner. Organised tawarruq is the standard example: the International Islamic Fiqh Academy held it impermissible in Resolution 179 (19/5), adopted in Sharjah in 2009, while some Sharia boards continue to accept it under conditions. A graph that represents both positions, with their grounds, gives the user what they need — the reasoning on each side and the authority each relies on — without pretending to settle a question that recognised scholars treat as open (El-Gamal, 2006).

Conclusions are therefore relative to an authority: compliant under AAOIFI standards, compliant in the view of a named board, contested between named positions. The skill asks which authority the user follows when that changes the answer.

## 5. A worked case: a "murabaha" without ownership

A bank's car-finance product is described as murabaha. The customer chooses a car and the bank pays the dealer on the customer's behalf; the bank never takes title; the customer repays the amount plus a 12 % mark-up in 36 instalments; late instalments incur 2 % per month, which the bank keeps as income.

**Figure 1.** Reasoning graph of the case, rendered from `examples/graphs/islamic-finance-reasoning.json`.

<!-- BEGIN GENERATED: mermaid-islamic-finance-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is the product compliant under<br/>AAOIFI standards?"}
    F1["<b>F1</b> The bank never takes title to or<br/>possession of the car; it only<br/>pays the dealer for the customer<br/><i>p 0.95</i>"]
    F2["<b>F2</b> The customer repays the amount<br/>advanced plus a 12 % mark-up in 36<br/>instalments"]
    F3["<b>F3</b> Late instalments incur 2 % per<br/>month, booked as the bank's income"]
    R1[["<b>R1</b> In murabaha the seller must own<br/>and possess the asset, actually or<br/>constructively, and bear its risk<br/>before selling it"]]
    R2[["<b>R2</b> Any stipulated increase on a loan<br/>or a debt in return for time is<br/>riba"]]
    R3[["<b>R3</b> A debtor may undertake to donate a<br/>late-payment amount to charity; it<br/>may not become income of the<br/>creditor"]]
    R4[["<b>R4</b> Gain accompanies liability for<br/>loss (al-ghunm bi-l-ghurm)"]]
    I1(("Sub · v 0.95"))
    K1("<b>K1</b> No valid sale takes place: in<br/>substance the bank lends money for<br/>the car<br/><i>v 0.95</i>")
    I2(("MP · v 0.95"))
    K2("<b>K2</b> The 12 % mark-up is a stipulated<br/>increase on a loan, hence riba<br/><i>v 0.95</i>")
    I3(("Sub · v 1.00"))
    K3("<b>K3</b> The 2 % monthly late charge kept<br/>as income is riba<br/><i>v 0.95</i>")
    X1[/"<b>X1</b> Some boards allow compensation<br/>(ta'widh) for the creditor's<br/>actual loss from late payment<br/><i>μ 0.40</i>"\]
    F4["<b>F4</b> The charge here is a fixed 2 % a<br/>month kept as income, not limited<br/>to an actual, proven loss<br/><i>p 0.95</i>"]
    C1(["<b>C1</b> As structured, the product is not<br/>compliant under AAOIFI standards<br/><i>v 0.95</i>"])
    T1[\"<b>T1</b> Restructure: the bank buys the car<br/>(itself or through the customer as<br/>its agent), takes title and risk,<br/>then sells it at a disclosed cost …"/]
    T2[\"<b>T2</b> Replace the late fee with a<br/>charity undertaking under AAOIFI<br/>SS 3"/]
    G1("<b>G1</b> ? The governing Sharia board and<br/>its fatwa on this product")
    R1 --> I1
    R4 --> I1
    F1 --> I1
    I1 ==> K1
    K1 --> I2
    F2 --> I2
    R2 --> I2
    I2 ==> K2
    F3 --> I3
    R2 --> I3
    R3 --> I3
    I3 ==> K3
    X1 -.->|attacks| K3
    F4 -.->|attacks| X1
    K2 -->|supports| C1
    K3 -->|supports| C1
    T1 -->|cures| K1
    T2 -->|cures| K3
    G1 -->|authority to confirm| C1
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
    class F1,F2,F3,F4 fact
    class R1,R2,R3,R4 rule
    class I1,I2,I3 inference
    class K1,K2,K3 claim
    class X1 objection
    class C1 conclusion
    class T1,T2 action
    class G1 gap
    linkStyle 12,13 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-islamic-finance-reasoning -->

Two independent lines of argument lead to non-compliance. In the first, the ownership condition of murabaha (AAOIFI Shari'ah Standard No. 8) and the maxim that gain accompanies liability for loss show that no sale takes place: the bank bears no ownership risk, so its return is a return on money lent, and the mark-up becomes a stipulated increase on a loan, which is riba. In the second, the late charge kept as income is an increase on a debt for delay; AAOIFI Shari'ah Standard No. 3 permits only an undertaking by the debtor to donate an amount to charity. A recognised difference of views is represented explicitly — some boards allow compensation for the creditor's actual loss from late payment — and answered on the facts: the charge here is a fixed 2 % a month kept as income and not tied to any proven loss. The conclusion is supported to 0.95, the differing position retains 0.05, and the crisp labelling places the conclusion IN and the position OUT.

The computed explanations are informative about the structure of the judgment. Because either defect suffices, no single fact, changed on its own, would overturn the conclusion: the analysis has two independent lines of support. The attribution gives the late-charge fact the largest share (0.62), since it alone carries one of the lines, while the absence of ownership and the mark-up share the other line (0.18 each); the differing position receives a small negative share and the fact that answers it a small positive one. The graph ends with remedies rather than only a verdict: the bank buys the car, itself or through the customer acting as its agent, takes title and risk, and then sells it at a disclosed cost plus mark-up, and the late fee becomes a charity undertaking. The product's Sharia board remains the authority that would confirm the restructured product, which the graph records as an open gap.

## 6. Screening, purification and zakat

Questions about shares and about zakat are largely computational and are treated as computed steps under a named methodology. Under AAOIFI Shari'ah Standard No. 21, a company passes the financial screens if interest-bearing debt and interest-bearing deposits and securities are each below 30 % of market capitalisation and impermissible income is below 5 % of revenue; index providers use other denominators and thresholds, and the skill names the methodology it applies. Purification of the impermissible share of income and the computation of zakat (nisab, the lunar year, the rate of one fortieth, and the known differences among schools, for example on personal jewellery) follow the same pattern: stated rules, computed values and explicit differences.

## 7. Limitations and ethics

The skill provides analysis, not a fatwa, and it recommends the product's Sharia board or a qualified scholar for a decision. It quotes standards, resolutions and hadith only when it can identify them, names the source and the translation, and marks anything unverified; standards are revised, and translations of technical terms are themselves interpretations. Sharia compliance and compliance with civil, banking and tax law are separate questions. The skill treats every school and community with respect, and its representation of disagreement is designed to inform rather than to adjudicate. Its usefulness to scholars, Sharia boards and lay users is a question for future evaluation, for example by asking Sharia reviewers to assess graph-based analyses of products whose rulings are known.

## 8. Conclusion

Islamic jurisprudence offers an explicit theory of how rulings are derived and extended, and Islamic finance turns on conditions that can be checked. Representing both in a semantic reasoning graph lets an assistant analyse a product the way a careful reviewer would — substance first, conditions next, positions with their holders, remedies at the end — and explain its analysis without claiming an authority that belongs to scholars.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/islamic-finance-reasoning`; worked case in `examples/islamic-finance-reasoning.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

AAOIFI. *Shari'ah Standards* (Standards No. 3: Procrastinating Debtor; No. 8: Murabahah to the Purchase Orderer; No. 21: Financial Paper (Shares and Bonds)). Accounting and Auditing Organization for Islamic Financial Institutions, Manama.

al-Darir, S. M. A. (1997). *Al-Gharar in Contracts and Its Effect on Contemporary Transactions*. Islamic Research and Training Institute, Islamic Development Bank.

Auda, J. (2008). *Maqasid al-Shariah as Philosophy of Islamic Law: A Systems Approach*. International Institute of Islamic Thought.

El-Gamal, M. A. (2006). *Islamic Finance: Law, Economics, and Practice*. Cambridge University Press.

Hallaq, W. B. (1997). *A History of Islamic Legal Theories: An Introduction to Sunni Usul al-Fiqh*. Cambridge University Press.

International Islamic Fiqh Academy. (2009). *Resolution No. 179 (19/5) on tawarruq: its reality and types*. 19th session, Sharjah, 26–30 April 2009.

Kamali, M. H. (2003). *Principles of Islamic Jurisprudence* (3rd ed.). Islamic Texts Society.

Muslim ibn al-Hajjaj. *Sahih Muslim*, Book of Musaqat (the hadith of the six commodities, narrated by 'Ubada ibn al-Samit).

*The Qur'an*, al-Baqara 2:275.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Usmani, M. T. (2002). *An Introduction to Islamic Finance*. Kluwer Law International.

## How to cite

```bibtex
@techreport{topal2026islamic,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Conditions, Maxims and Qiyas as a Graph: An Explainable Skill for Sharia-Compliance Reasoning in Islamic Finance},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-05},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
