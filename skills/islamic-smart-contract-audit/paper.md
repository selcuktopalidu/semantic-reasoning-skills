# Sharia Compliance in Code: An Explainable Skill for Auditing Islamic Smart Contracts

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-14 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Islamic finance products are increasingly offered as smart contracts: profit-sharing vaults, murabaha and ijara financing, sukuk tokens, gold tokens and takaful pools. Their compliance is usually certified by reviewing documents, while the contracts that actually move the money are code, often upgradeable after deployment. The gap between the two is where non-compliance hides. A vault described as a mudaraba may pay a fixed return, a late-payment fee may flow to the creditor, and a key may be able to change any term at will. This report presents an open Agent Skill that audits such contracts for compliance with a standard the user fixes, by default the AAOIFI Shari'ah Standards, and records the result as a semantic reasoning graph. The skill reads what the code does with money, ownership and risk, and classifies that behaviour against the contract the product claims to be. The product's label enters only as an objection, answered by the maxim that contracts follow meanings, not words. It then checks each condition of the claimed contract, looks for riba, gharar and maysir in their code-level forms, and treats the governance of upgrades as a question of fiqh as well as of security. A worked case on a hypothetical "Halal Yield Vault" illustrates the method. The skill applies published standards to code; it does not issue fatwas.

**Keywords:** Islamic finance; Sharia compliance; smart contracts; mudaraba; riba; gharar; AAOIFI; upgradeability; argumentation; explainable AI; large language models

---

## 1. Introduction

Islamic finance rests on contracts whose validity depends on their substance: who owns what and when, who bears which risk, and whether any party receives an increase it has not earned through trade or partnership (Usmani, 2002; El-Gamal, 2006). Smart contracts promise to make such substance enforceable, and a literature has grown around the idea of Islamic finance on blockchains (Mohamed & Ali, 2019). They also change where the substance lives. In a conventional product the Sharia board reviews documents, and the institution's operations are expected to follow them. In a smart-contract product the operations are the code, and the code can differ from the documents. If it is upgradeable, it can even change after the board has signed off.

A Sharia audit of such a product is therefore two audits in one. The first asks whether the program is sound. The second asks whether it faithfully implements a permissible contract, and it must be answered from the code, because that is what the depositors' money obeys. This report describes a skill that performs the second audit alongside the first. It builds on the Islamic finance reasoning skill (Topal, 2026b), whose reference file on rulings, maxims and screening it shares, and on the framework report (Topal, 2026a).

## 2. Substance over form

The principle that decides most cases is old. Article 3 of the Ottoman civil code, the Majalla, states that in contracts effect is given to intentions and meanings, not to words and forms (Tyser, Demetriades & Ismail Haqqi Effendi, 1901). It belongs to the body of legal maxims through which jurists generalise across cases (Kamali, 2003). Applied to code, the maxim means that function names, comments and white papers do not classify a contract; behaviour does. A payout computed as a fixed percentage of capital, paid whatever the venture earns and guaranteed by the operator, is a loan with a stipulated increase, whatever the variable is called.

The skill gives the maxim a precise place in the argument. The step that classifies the contract cites the code. The label in the documents enters as the strongest objection to that classification and is answered by the maxim. The reader can see exactly what the label claimed and why it does not decide.

## 3. From fiqh to code

The skill maps each nominate contract onto what must be checked in code. Table 1 condenses the mapping for the contracts most often implemented on chain. The skill's reference file gives the full version, with late payment, salam, istisna and takaful.

*Table 1. Conditions of selected contracts in the AAOIFI Shari'ah Standards and the corresponding checks in code.*

| contract (standard) | condition | check in the code |
|---|---|---|
| mudaraba (No. 13) | profit shared as a ratio of actual profit, fixed at contracting; losses on capital unless the manager is at fault; no guarantee by the manager | payouts derived from realised profit and the ratio; no rate on capital; losses written down pro rata; no guarantee function; ratio not changeable by one side |
| murabaha (No. 8) | seller owns and possesses the asset before selling; price fixed once sold; no increase for late payment (No. 3) | ownership or custody recorded before the sale event; price immutable; penalties routed to charity |
| ijara (No. 9) | lessor owns the asset and bears the risks of ownership | who bears loss or destruction of the asset; rent schedule per period |
| sukuk (No. 17) | holders own undivided shares in assets, usufructs or projects | tokens tied to identified assets; distributions from their income |
| qard (No. 19) | repayment without stipulated increase | fees on loans beyond actual cost |
| gold and currency (Nos. 1, 57) | spot settlement of both counter-values | both legs settled in one transaction; gold tokens backed by allocated metal |

Each row turns a condition into a property of code that can be checked by reading and, often, by a test. The prohibition of riba itself rests on the Qur'an (2:275) and needs no argument here; what needs care is recognising it, and gharar and maysir with it, in code. They appear in recognisable code-level forms. Riba shows up as a rate on capital, an interest-bearing strategy or receipt token, or a late fee credited to the creditor. Gharar and jahala show up as terms that an administrator can change after contracting, and as payouts that depend on undefined inputs. Maysir shows up as prize pools and lotteries, including "no-loss" lotteries funded by pooled interest. Minor gharar is tolerated in the classical analysis (al-Darir, 1997), so the skill grades it with an explicit membership function instead of flagging every uncertainty.

## 4. Governance as a question of fiqh

Upgradeability is normally discussed as a security risk. In a Sharia audit it is also a question about the contract itself. If one party can change the profit ratio, the price or the investment strategy at will, the counter-value is not known at contracting. Advance consent to "whatever the operator later decides" does not make it known. A board's approval of a white paper, moreover, does not bind code that can be replaced the next day. The skill therefore asks whether the board's approval covers the deployed bytecode and every later change. It recommends three on-chain mechanisms: upgrades and parameter changes behind a timelock and a multisig or veto held by the board, a published hash of each resolution tied to the code version, and an exit for depositors before new terms apply to them.

## 5. A worked case

The Halal Yield Vault (HYV) is a hypothetical vault whose white paper calls it a mudaraba with an expected profit of 8 % a year. Its code accrues 8 % a year on each deposit by time. It repays principal plus accrued return on withdrawal, covering any shortfall from the operator's reserve. It supplies the deposits to an interest-bearing lending pool. Its proxy administrator is a single key that can upgrade the contract or change the strategy at once. Figure 1 shows the graph the skill produces.

*Figure 1. Semantic reasoning graph of the HYV audit, generated from `examples/graphs/islamic-smart-contract-audit.json`.*

<!-- BEGIN GENERATED: mermaid-islamic-smart-contract-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is the Halal Yield Vault a valid<br/>mudaraba under the AAOIFI<br/>standards?"}
    E1[/"<b>E1</b> Vault.sol:23-31 pays every<br/>depositor 8 % a year on the amount<br/>deposited, accrued per second,<br/>whatever the vault earns"/]
    E2[/"<b>E2</b> Vault.sol:95-97 withdraw repays<br/>principal plus accrued() even<br/>after a loss, covering any<br/>shortfall from the operator's …"/]
    R1[["<b>R1</b> AAOIFI SS 13 (mudaraba): profit is<br/>a ratio of actual profit agreed at<br/>contracting; losses fall on the<br/>capital unless the manager is …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> In substance HYV is a loan with a<br/>stipulated 8 % increase, not a<br/>mudaraba<br/><i>v 1.00</i>")
    X1[/"<b>X1</b> The white paper calls HYV a<br/>mudaraba and the 8 % an expected<br/>profit, not a promise<br/><i>μ 0.50</i>"\]
    R2[["<b>R2</b> Majalla, art. 3: in contracts,<br/>effect is given to intentions and<br/>meanings, not to words and forms"]]
    R3[["<b>R3</b> Riba: a stipulated increase on a<br/>loan, or income from lending at<br/>interest, is prohibited (Qur'an<br/>2:275)"]]
    I2(("MP · v 1.00"))
    E3[/"<b>E3</b> Strategy.sol:51 supplies the<br/>deposits to an interest-bearing<br/>lending pool"/]
    I3(("MP · v 1.00"))
    C1(["<b>C1</b> As coded, HYV is an<br/>interest-bearing deposit, not a<br/>mudaraba: it guarantees 8 % on<br/>capital and earns it by lending at …<br/><i>v 1.00</i>"])
    E4[/"<b>E4</b> ProxyAdmin is owned by one<br/>externally owned account;<br/>upgradeTo and setStrategy take<br/>effect at once; the Sharia board …"/]
    R4[["<b>R4</b> The terms of a contract, above all<br/>the profit ratio or price, must be<br/>known and agreed at contracting; a<br/>term one party can change at will …"]]
    I4(("MP · v 1.00"))
    X2[/"<b>X2</b> Depositors accepted terms of use<br/>that let the operator change<br/>parameters<br/><i>μ 0.50</i>"\]
    R5[["<b>R5</b> Consent in advance to a rate that<br/>one party will set later leaves<br/>the counter-value unknown at<br/>contracting"]]
    C2(["<b>C2</b> The operator can change HYV's rate<br/>and strategy alone and at once, so<br/>its terms are not fixed at<br/>contracting and no Sharia approval …<br/><i>v 0.80</i>"])
    G1("<b>G1</b> ? Whether the Sharia board<br/>reviewed the deployed bytecode or<br/>only the white paper")
    T1[\"<b>T1</b> Replace the fixed rate with a<br/>profit-sharing ratio applied to<br/>realised net profit, with losses<br/>borne by capital except for …"/]
    T2[\"<b>T2</b> Invest only in screened assets<br/>(sukuk, murabaha or ijara<br/>receivables) and route any<br/>impermissible income to charity in …"/]
    T3[\"<b>T3</b> Put upgrades and parameter changes<br/>behind a timelock and a multisig<br/>that includes the Sharia board,<br/>publish the hash of each …"/]
    E1 --> I1
    E2 --> I1
    R1 --> I1
    I1 ==> K1
    X1 -.->|attacks| K1
    R2 -.->|attacks| X1
    K1 --> I2
    R3 --> I2
    I2 ==> C1
    E3 --> I3
    R3 --> I3
    I3 ==> C1
    E4 --> I4
    R4 --> I4
    I4 ==> C2
    X2 -.->|attacks| C2
    R5 -.->|attacks 0.80| X2
    G1 -->|would show whether| C2
    T1 -->|remedies| C1
    T2 -->|remedies| C1
    T3 -->|remedies| C2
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
    class E1,E2,E3,E4 evidence
    class R1,R2,R3,R4,R5 rule
    class I1,I2,I3,I4 inference
    class K1 claim
    class X1,X2 objection
    class C1,C2 conclusion
    class G1 gap
    class T1,T2,T3 action
    linkStyle 4,5,15,16 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-islamic-smart-contract-audit -->

The first conclusion, with support 1.00, is that HYV as coded is an interest-bearing deposit, not a mudaraba. The classification step finds two of the conditions of Standard No. 13 broken, a return fixed on capital and a guarantee by the manager, so in substance the contract is a loan with an increase. A second, independent line runs from the strategy: whatever the payout formula, the vault's income is interest. Because the lines are independent, no single premise, changed on its own, would overturn the conclusion. Correcting the payout alone would still leave a vault that lends at interest. The attribution shows the asymmetry: the strategy fact carries 0.67, and the two payout facts, which are needed together, 0.17 each. The label objection is answered by the Majalla maxim. Because the maxim is a background rule, held fixed in the attribution, defeating the label costs the conclusion nothing.

The second conclusion, with support 0.80, is that the operator can change the rate and the strategy alone and at once, so the terms are not fixed at contracting and no Sharia approval binds the deployed code. The serious objection is advance consent through the terms of use. It is answered by the analysis of gharar with weight 0.8, not 1, because some jurists accept a price fixed later by an outside reference such as the market, though not one left to a party's discretion. The gap beside this conclusion asks whether the board reviewed the deployed bytecode at all.

The remedies attached to the graph are a profit-sharing ratio applied to realised net profit with losses borne by capital, investment only in screened assets with impermissible income routed to charity in code, and the governance mechanisms of Section 4. Each names the condition it satisfies, so the board can check them one by one.

## 6. Positions on digital assets

Many products raise a prior question: whether the digital assets they hold or pay out are themselves permissible. Positions differ and are tied to particular assets, uses and dates. Turkey's Presidency of Religious Affairs stated in November 2017 that buying and selling virtual currencies was not religiously appropriate at that stage (Yeni Şafak, 2017). Indonesia's Council of Ulama held in November 2021 that using cryptocurrency as currency is impermissible and that crypto-assets traded as commodities are invalid unless they meet the conditions of a tradable good, with an underlying and a clear benefit (Majelis Ulama Indonesia, 2021). Malaysia's Securities Commission Shariah Advisory Council resolved in July 2020 that investing and trading in digital currencies and digital tokens on registered exchanges is permissible in principle (The Edge Markets, 2020). The skill does not choose among such positions. It represents each as a separate rule node with its source and date, follows the authority the user names, and states where others disagree.

## 7. Limitations

The skill applies published standards to code; it does not issue fatwas, and its conclusions are inputs to a Sharia board's decision, not substitutes for it. The mapping in Table 1 covers the contracts most often implemented on chain and will need extension for hybrid structures. Where schools or bodies differ, the skill can represent the difference, but it cannot settle it. Off-chain facts, such as the assets behind a sukuk token, enter only as evidence or gaps. The method has not been evaluated empirically. Natural evaluations would compare the skill's findings with Sharia board reviews of the same deployed contracts, and would measure how often the code of products marketed as compliant departs from their documents.

## 8. Conclusion

When a contract is code, its compliance is a property of the code. Reading the behaviour, classifying it by substance, checking each condition of the claimed contract and treating the governance of upgrades as part of the contract gives Sharia boards and users an audit they can follow step by step, with the label in its proper place: an objection to be answered, not a verdict.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/islamic-smart-contract-audit`; worked case in `examples/islamic-smart-contract-audit.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

AAOIFI. *Shari'ah Standards* (Standards No. 1: Trading in Currencies; No. 3: Procrastinating Debtor; No. 8: Murabahah; No. 9: Ijarah; No. 13: Mudarabah; No. 17: Investment Sukuk; No. 19: Loan (Qard); No. 57: Gold and Its Trading Controls). Accounting and Auditing Organization for Islamic Financial Institutions, Manama.

al-Darir, S. M. A. (1997). *Al-Gharar in Contracts and Its Effect on Contemporary Transactions*. Islamic Research and Training Institute, Islamic Development Bank.

El-Gamal, M. A. (2006). *Islamic Finance: Law, Economics, and Practice*. Cambridge University Press.

Kamali, M. H. (2003). *Principles of Islamic Jurisprudence* (3rd ed.). Islamic Texts Society.

Majelis Ulama Indonesia. (2021, November 12). *Keputusan fatwa hukum uang kripto atau cryptocurrency* [Ijtima' Ulama Komisi Fatwa se-Indonesia VII, 9–11 November 2021]. https://mui.or.id/berita/32209/

Mohamed, H., & Ali, H. (2019). *Blockchain, Fintech, and Islamic Finance: Building the Future in the New Islamic Digital Economy*. De Gruyter.

The Edge Markets. (2020, July 7). *SC Shariah Advisory Council permits trading of digital assets, says chairman*. https://theedgemarkets.com/article/sc-shariah-advisory-council-permits-trading-digital-assets-says-chairman

*The Qur'an*, al-Baqara 2:275.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Topal, S. (2026b). *Conditions, Maxims and Qiyas as a Graph: An Explainable Skill for Sharia-Compliance Reasoning in Islamic Finance* (Technical Report SRS-2026-05). İzmir Demokrasi University.

Tyser, C. R., Demetriades, D. G., & Ismail Haqqi Effendi (Trans.). (1901). *The Mejelle: Being an English Translation of Majallah el-Ahkam-i-Adliya and a Complete Code on Islamic Civil Law*.

Usmani, M. T. (2002). *An Introduction to Islamic Finance*. Kluwer Law International.

Yeni Şafak. (2017, November 28). *Bitcoin caiz mi?* https://www.yenisafak.com/bitcoin-caiz-mi-h-2843237

## How to cite

```bibtex
@techreport{topal2026islamicsc,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Sharia Compliance in Code: An Explainable Skill for Auditing Islamic Smart Contracts},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-14},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
