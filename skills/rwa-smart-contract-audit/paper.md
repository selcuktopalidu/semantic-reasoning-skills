# Auditing Tokenized Real-World Assets: Linking On-Chain Controls to Off-Chain Rights in a Semantic Reasoning Graph

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-10 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

A tokenized fund unit, bond or other real-world asset is recorded on two ledgers. One is the set of balances on a public chain; the other is the registers, books and custody records that give those balances legal meaning. Auditing such a product means auditing both and the link between them, and the failures that matter most tend to sit in that link: a transfer restriction enforced on one code path but not on another, a net asset value that reaches the contract unchecked, a privileged power held by a single key. This report presents an open Agent Skill that guides a language-model assistant through such an audit and records the result as a semantic reasoning graph. In that graph a holder's right is a claim that needs on-chain and off-chain support together. Code findings rest on quoted code, a violated rule and, where possible, a test, and the strongest defence of the code appears as an explicit objection. Facts the chain cannot show remain visible as gaps. Explanations computed from the graph show which evidence carries each finding and what would overturn it. A worked case on a hypothetical tokenized Treasury-bill fund illustrates the method.

**Keywords:** tokenization; real-world assets; security tokens; ERC-3643; smart contract audit; oracles; argumentation; explainable AI; large language models

---

## 1. Introduction

Tokenized money market funds, Treasury-bill funds and bonds have moved over the last few years from pilots to products that hold investors' money. Their appeal is operational: transfers settle in minutes, ownership records update themselves, and the units can be used inside other on-chain applications. Their risk is that the token is only half of the product. Szabo (1997) described smart contracts as a way of formalising and securing relationships over public networks, and a tokenized asset shows both what that achieves and where it stops. The contract can enforce who holds how many units. Whether those units are a share in a fund, a claim on a vehicle or nothing in particular is decided by documents, registers and law that the contract never sees.

An audit has to cover both halves, and the hardest questions concern the joint between them. A contract-level review in the style of the attack surveys (Atzei, Bartoletti & Cimoli, 2017) will find a missing check, but it cannot tell whether that check carried a legal obligation. A legal review of the offering documents will describe the holder's rights, but it cannot tell whether the code honours them on every path. Language-model assistants are increasingly asked to do the first kind of review and sometimes the second. Left to themselves, they tend to produce checklists or confident findings with no anchor in the code.

The skill described here applies the evidential discipline of the code-audit skill (Topal, 2026b) and the semantic reasoning graph of the framework report (Topal, 2026a) to this joint. Section 2 sets out the two ledgers and what links them. Section 3 describes the three places where the link usually breaks. Section 4 summarises the skill, Section 5 works through a case, and Sections 6 and 7 discuss what the graph contributes and what it does not.

## 2. A claim recorded twice

The first question in any tokenization audit is what the token legally is. It may be a unit of a fund, a note issued by a special purpose vehicle, a share, a tokenized deposit, or a contractual claim against a platform. The answer fixes who the holder's counterparty is and what happens in insolvency. It also fixes which legal regime applies. In the European Union, crypto-assets that qualify as financial instruments stay under the existing financial-services rules rather than under the Markets in Crypto-Assets Regulation (European Union, 2023). The DLT Pilot Regime lets market infrastructures trade and settle such instruments on distributed ledgers under adjusted rules (European Union, 2022). In the United States, whether a token is a security still turns on the investment-contract test of *SEC v. W. J. Howey Co.* (1946) and on the instrument it represents. The skill treats this frame as the user's to fix. It records the frame and checks controls against it, and it says which questions need counsel instead of answering them.

The second question is which record prevails when the two ledgers disagree. Some arrangements make the chain the register of ownership. Others keep a transfer agent's register as the legal record and treat the chain as a mirror. In the second case, an on-chain transfer that the register does not accept leaves a buyer holding a token that may represent nothing. The skill asks the assistant to name, for each right the token is meant to carry, three things: the on-chain mechanism that represents it, the off-chain process that honours it, and the document that defines it. Ownership share, redemption, income, vote and rank in insolvency are the usual candidates. A right whose off-chain process cannot be verified becomes a claim with a gap beside it, and the gap is part of the answer.

## 3. Where the link breaks

In practice the link between the ledgers fails in three places, which the skill calls paths, prices and powers.

*Paths.* Eligibility rules are universal statements. On every path that changes balances or allowances, the receiver must be eligible. A contract can satisfy that statement on `transfer` and violate it on `transferFrom`, on a signature-based approval, on a mint, a forced transfer or a bridge. It can even violate it through an integration, because a pool or escrow that holds the token is itself a holder. Standards for permissioned tokens such as ERC-3643 consult an identity registry and a compliance module on transfers for this reason. In OpenZeppelin Contracts 5, every balance change runs through one internal function, so a check placed there covers every path at once. Because the statement is universal and the set of paths is finite, a single unchecked path refutes it, and the refutation is deductive.

*Prices.* Subscriptions and redemptions are priced at the net asset value per unit, which someone computes off chain and someone or something delivers to the contract. The route can be an oracle, a signed update or an administrator's transaction. Each route can be late, wrong or zero. The OWASP Smart Contract Top 10 lists price-oracle manipulation among the most common weaknesses (OWASP, 2026). For tokenized assets the more frequent problem is not manipulation but plain staleness and invalid values. Behind the price there is often a liquidity mismatch as well: instant redemption on chain promised against an asset that settles in days. That is the structure of the bank run modelled by Diamond and Dybvig (1983), and the audit should say whether the product carries it.

*Powers.* Regulated tokens need powers that permissionless tokens avoid: freezing addresses, forcing transfers to comply with court orders, recovering units from lost wallets, pausing, minting and upgrading. They are legitimate, and they are also the largest attack surface of the product. The literature on decentralised finance treats such powers as governance and centralisation risks (Werner et al., 2022). For tokenized assets the question is narrower and more concrete. Who holds each power, under what threshold and delay, with what logging, and is each use tied to a documented legal basis? One key that can force-transfer every holder's units is a finding even when the power is intended.

## 4. The skill

The skill opens by fixing the frame: the asset and its legal wrapper, the jurisdiction and rules, the deployed contracts, the documents and the off-chain parties. It then maps the two ledgers as entity nodes linked by labelled relations and states the invariants that should hold across them. Supply on every chain must not exceed the units held. Only eligible holders may hold. Redemptions are paid at NAV, rounded in the fund's favour. Distributions reach the holders of record. Eligibility is checked function by function. The issuance and redemption flow is traced step by step, and when it has several stages it can be model-checked with the explicit-state checker shared with the game- and workflow-audit skill. Distributions, custody and reconciliation come next, then the privileged powers.

Every finding follows the evidence pattern of the code-audit skill. It needs the location and quoted code or document text, the rule it breaks, a concrete failure scenario, and the mitigations that were checked, recorded as attacks on the finding. It also needs a confidence level and a fix with its regression test. Demonstrations are tests on a local chain or a local fork, never transactions against live contracts.

## 5. A worked case

HTF is a hypothetical tokenized Treasury-bill fund whose units may be held only by investors verified by its transfer agent. Its token checks the registry in `transfer` and inherits `transferFrom` unchanged. Its `redeem` function prices units with the oracle's answer as delivered:

```solidity
require(registry.isVerified(to), "receiver not verified");              // HTFToken.sol:41, in transfer
(, int256 nav, , uint256 updatedAt, ) = navOracle.latestRoundData();     // :88, in redeem
uint256 usdc = shares * uint256(nav) / 1e20;                             // :89
```

Figure 1 shows the graph the skill produces for the two questions, whether the holder rule holds and whether redemptions are priced safely.

*Figure 1. Semantic reasoning graph of the HTF audit, generated from `examples/graphs/rwa-smart-contract-audit.json`.*

<!-- BEGIN GENERATED: mermaid-rwa-smart-contract-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Does HTF enforce its<br/>eligible-holder rule and price<br/>redemptions safely?"}
    N1["<b>N1</b> HTFToken: ERC-20 fund units with<br/>an identity registry"]
    N2["<b>N2</b> Transfer agent's register of unit<br/>holders"]
    E1[/"<b>E1</b> HTFToken.sol:41 transfer requires<br/>a verified receiver"/]
    E2[/"<b>E2</b> HTFToken.sol does not override<br/>transferFrom; the inherited<br/>ERC20.transferFrom moves balances<br/>without consulting the registry"/]
    R1[["<b>R1</b> A permissioned token's holder<br/>restriction must hold on every<br/>path that changes balances<br/>(ERC-3643 requires a verified …"]]
    I1(("Cases · v 1.00"))
    E3[/"<b>E3</b> Foundry test: verified holder A<br/>approves B; B calls<br/>transferFrom(A, U, 100e18) for an<br/>unverified U; the call succeeds …"/]
    X1[/"<b>X1</b> The fund's web app only lets<br/>verified investors start a<br/>transfer<br/><i>μ 0.30</i>"\]
    E4[/"<b>E4</b> transferFrom is an external<br/>function of a public contract and<br/>can be called directly, without<br/>the app"/]
    C1(["<b>C1</b> HTF's eligible-holder rule can be<br/>bypassed through approve and<br/>transferFrom (high severity;<br/>confirmed by test)<br/><i>v 1.00</i>"])
    G1("<b>G1</b> ? Whether the transfer agent's<br/>register or the chain is the legal<br/>record of ownership; this decides<br/>what an unverified holder actually …")
    T1[\"<b>T1</b> Enforce the registry check in<br/>_update (OpenZeppelin 5), which<br/>every transfer, mint and burn<br/>passes through, and keep E3 as a …"/]
    E5[/"<b>E5</b> HTFToken.sol:88-89 redeem reads<br/>the NAV feed and uses the answer<br/>without checking updatedAt or that<br/>it is positive"/]
    R2[["<b>R2</b> An oracle answer must be checked<br/>for freshness and validity before<br/>it prices a payout (OWASP<br/>SC03:2026 Price Oracle …"]]
    I2(("MP · v 1.00"))
    C2(["<b>C2</b> Redemptions can be priced at a<br/>stale or invalid NAV (medium<br/>severity)<br/><i>v 0.80</i>"])
    X2[/"<b>X2</b> A Treasury-bill fund's NAV barely<br/>moves between daily updates, so a<br/>stale price costs holders little<br/><i>μ 0.50</i>"\]
    E6[/"<b>E6</b> An invalid answer is not a small<br/>move: with nav = 0, line 89 pays<br/>nothing while redeem still burns<br/>the shares"/]
    G2("<b>G2</b> ? The NAV feed's update interval<br/>and alarms, and the largest NAV<br/>move between two updates")
    T2[\"<b>T2</b> Require updatedAt within the<br/>feed's heartbeat and nav #gt; 0,<br/>and pause redemptions while the<br/>feed is stale"/]
    N1 -->|mirrors| N2
    E1 --> I1
    E2 --> I1
    R1 --> I1
    I1 ==> C1
    E3 -->|supports| C1
    X1 -.->|attacks| C1
    E4 -.->|attacks| X1
    G1 -->|consequence depends on| C1
    T1 -->|fixes| C1
    E5 --> I2
    R2 --> I2
    I2 ==> C2
    X2 -.->|attacks| C2
    E6 -.->|attacks 0.80| X2
    G2 -->|severity depends on| C2
    T2 -->|fixes| C2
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
    class N1,N2 entity
    class E1,E2,E3,E4,E5,E6 evidence
    class R1,R2 rule
    class I1,I2 inference
    class X1,X2 objection
    class C1,C2 conclusion
    class G1,G2 gap
    class T1,T2 action
    linkStyle 6,7,13,14 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-rwa-smart-contract-audit -->

The first conclusion is that the holder rule can be bypassed through approve and `transferFrom`. It is reached by case analysis over the balance-changing paths and confirmed by a local test in which 100 units reach an unverified address. Its support is 1.00. The attribution gives the test the largest share (0.63) and the two facts read from the code 0.16 each. The fact that answers the defence carries 0.12. That defence is the claim that the fund's web app lets only verified investors start a transfer, and it pulls the conclusion down by 0.06 before it is answered. No single premise, changed on its own, would overturn the finding, because reading and testing establish it independently. What the finding means for an unverified holder depends on which register is the legal record, and that stays in the graph as a gap.

The second conclusion is that redemptions can be priced at a stale or invalid NAV. It is a direct application of the oracle rule and is graded medium. Its weight sits on the quoted code (0.85). The objection that a Treasury-bill NAV barely moves between daily updates is fair for routine staleness. It is answered only for invalid values: with a zero answer the function burns the shares and pays nothing. The answer therefore attacks with weight 0.8, which leaves the conclusion at 0.80. The counterfactual names the code fact as the one premise whose loss would overturn it.

## 6. What the graph adds

The most useful property of the graph in this domain is that it keeps the off-chain half in view. A checklist can mark "transfer restrictions: fail" and move on. The graph shows the failing path, and next to it the open question that decides what the failure means in law. A reviewer from the issuer's legal team and a reviewer from its engineering team can then argue about the same object.

The case analysis also gives the finding a logical status that auditors use informally but rarely state. A universal restriction over a finite set of paths is refuted by one counterexample. That is why the step is deductive, and why a test adds an independent line of support rather than merely more confidence. Static analysers find missing checks well (Feist, Grieco & Groce, 2019), but they cannot know which checks carry legal obligations. The graph records that knowledge in the rule node and in the right it protects.

Weighted attacks give the severity debate a precise form. The objection about routine staleness is not wrong, and the graph does not pretend it is. It shows how much of it survives, and the conclusion's value reflects that.

## 7. Limitations

The skill reviews code and documents; it does not give legal, tax or investment advice, and its reading of an offering document can be wrong in ways that only counsel would see. Off-chain facts enter the graph as evidence only when a document or record supports them; everything else stays a gap, which is honest but means that many audits will end with open questions. The worked case is constructed to illustrate the method, and no claim is made here about how often the skill finds real defects or how often its findings are false. Natural evaluations would be a corpus of permissioned-token contracts with seeded defects in eligibility paths, oracle handling and privileged powers; a comparison of the skill's findings with those of professional audits of the same contracts; and a study of how reviewers from legal and engineering backgrounds use the graph when they disagree.

## 8. Conclusion

Tokenization puts one claim on two ledgers, and the audit has to follow the claim across both. Treating each right as a claim that needs on-chain and off-chain support, each code finding as an argument from quoted code, and each unverifiable fact as a visible gap turns that requirement into a structure an assistant can follow and a reviewer can check.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/rwa-smart-contract-audit`; worked case in `examples/rwa-smart-contract-audit.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Atzei, N., Bartoletti, M., & Cimoli, T. (2017). A survey of attacks on Ethereum smart contracts (SoK). In *Principles of Security and Trust (POST 2017)*, Lecture Notes in Computer Science 10204 (pp. 164–186). Springer.

Diamond, D. W., & Dybvig, P. H. (1983). Bank runs, deposit insurance, and liquidity. *Journal of Political Economy, 91*(3), 401–419.

ERC-3643: T-REX – Token for Regulated EXchanges. Ethereum Improvement Proposals. https://eips.ethereum.org/EIPS/eip-3643

European Union. (2022). Regulation (EU) 2022/858 of the European Parliament and of the Council of 30 May 2022 on a pilot regime for market infrastructures based on distributed ledger technology.

European Union. (2023). Regulation (EU) 2023/1114 of the European Parliament and of the Council of 31 May 2023 on markets in crypto-assets.

Feist, J., Grieco, G., & Groce, A. (2019). Slither: A static analysis framework for smart contracts. In *2019 IEEE/ACM 2nd International Workshop on Emerging Trends in Software Engineering for Blockchain (WETSEB)* (pp. 8–15).

OWASP Foundation. (2026). *OWASP Smart Contract Top 10:2026*. https://scs.owasp.org/sctop10/

*SEC v. W. J. Howey Co.*, 328 U.S. 293 (1946).

Szabo, N. (1997). Formalizing and securing relationships on public networks. *First Monday, 2*(9).

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Topal, S. (2026b). *Evidence-Bound Code Audits: Contracts, Taint Paths and Argument Graphs for Explainable Software Review* (Technical Report SRS-2026-08). İzmir Demokrasi University.

Werner, S. M., Perez, D., Gudgeon, L., Klages-Mundt, A., Harz, D., & Knottenbelt, W. J. (2022). SoK: Decentralized finance (DeFi). In *Proceedings of the 4th ACM Conference on Advances in Financial Technologies (AFT '22)* (pp. 30–46).

## How to cite

```bibtex
@techreport{topal2026rwa,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Auditing Tokenized Real-World Assets: Linking On-Chain Controls to Off-Chain Rights in a Semantic Reasoning Graph},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-10},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
