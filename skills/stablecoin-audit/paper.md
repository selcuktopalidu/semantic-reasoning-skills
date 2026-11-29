# Is It Really Backed? An Explainable Audit Method for Stablecoins Combining Reserve Analysis and Model Checking

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-11 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

"Fully backed" is the central promise of a stablecoin, and it is usually checked against a single document: an attestation that reports reserves and tokens outstanding at a date. That check covers only half of the promise. Backing is a conjunction of two claims. The reserves must be sufficient, eligible and liquid. Tokens must also be created only against funds actually received and destroyed when redeemed. The first claim is a matter of arithmetic under a rule; the second is a property of code and operations. This report presents an open Agent Skill that audits both halves and records the result as a semantic reasoning graph. Reserve adequacy is computed in code under an explicitly chosen rule, such as the reserve requirements of the US GENIUS Act or the issuance rules of the EU's MiCA Regulation. Issuance is abstracted into a small state machine whose invariants an exhaustive checker tests, and every counterexample it finds becomes a test against the contract. In a worked case, a hypothetical coin reports 101 % coverage, holds 90 % in eligible assets, and has a fast-mint path that can leave tokens permanently unbacked. The explanations computed from the graph show how each verdict depends on the chosen rule and on the fidelity of the model.

**Keywords:** stablecoins; reserves; attestation; GENIUS Act; MiCA; model checking; invariants; argumentation; explainable AI; large language models

---

## 1. Introduction

A stablecoin is a promise to pay a fixed amount of money on demand, issued by an entity that invests the proceeds. That makes it, in economic terms, a close relative of a bank deposit and of the private bank notes of the nineteenth century, a comparison that Gorton and Zhang (2023) develop in detail. Its stability depends on whether holders believe the promise. When they stop believing it, they run, as depositors do in the model of Diamond and Dybvig (1983). Recent history supplies both kinds of failure. In March 2023 a large fiat-backed coin traded well below its peg for a weekend because part of its reserves sat in a bank that had just failed. In May 2022 an algorithmic coin with no full external backing collapsed in a run that Liu, Makarov and Schoar (2023) reconstruct transaction by transaction.

Faced with such risks, users, analysts and increasingly language-model assistants ask the same question: is it really backed? The question is usually answered by reading the latest attestation. That is not wrong, but it answers less than the question asks, for two reasons. An attestation reports totals at a date. Whether those totals count depends on a rule about which assets are eligible, and the attestation does not apply the rule. More fundamentally, the attestation says nothing about whether the issuance process can create tokens that no reserve stands behind.

This report describes a skill that separates the two halves of the question and answers each by the method suited to it: computation under a stated rule for the reserves, and model checking of an explicit abstraction for the issuance. Both feed one semantic reasoning graph (Topal, 2026a), whose explanations make the dependence of each verdict on its premises visible.

## 2. Backing as a conjunction

Regulation has begun to write both halves down. The US GENIUS Act, signed in July 2025, requires permitted payment stablecoin issuers to hold reserves at least one to one in a closed list of assets. The list covers currency, deposits at insured institutions, Treasury bills, notes and bonds with no more than 93 days to maturity, certain repurchase agreements, government money market funds and similar government-issued assets approved by the regulators. It also forbids paying holders interest for holding the coin (United States Congress, 2025). The EU's MiCA Regulation requires e-money tokens to be issued at par value and on the receipt of funds, and redeemed at par at any time (European Union, 2023, Art. 49). The first of these provisions concerns the assets. The phrase "on the receipt of funds" concerns issuance.

The skill treats the two as separate conclusions, each with its own evidence, confidence and gaps. A third conclusion, about the peg's resilience in a run, draws on both and on the redemption terms. Keeping them apart matters because they fail differently. A reserve shortfall is visible in a report and can be repaired by rebalancing. An issuance defect may be invisible in every report until the day a deposit fails, and then it is permanent. The same split applies to crypto-collateralised and algorithmic designs, whose economics Klages-Mundt et al. (2020) set out. There the assets are on-chain collateral or a sister token, and the issuance rules are the collateral ratios and liquidations or the expansion and contraction mechanism. The worked case below is fiat-backed because that is where the two halves are easiest to see.

## 3. Reserves: arithmetic under a rule

The reserve analysis is simple arithmetic, and the skill insists that it be done in code and shown. What makes it more than arithmetic is the frame. Total coverage divides all reported reserves by tokens outstanding. Eligible coverage divides only the assets the chosen rule admits. A liquidity ladder asks how much could be turned into cash on the same day, the next day and within a week, compared with a plausible run. The analysis also notes concentration by bank and custodian, maturity and interest-rate risk, encumbrance, and the count of tokens on every chain, bridged ones included, each counted once.

Table 1 shows the reserves of the worked case of Section 5 under the GENIUS frame.

*Table 1. Reserves of the hypothetical coin USDX at the attestation date, 30 September 2026 (US$ millions; 1,000M tokens outstanding).*

| asset class | amount | eligible under the GENIUS list |
|---|---|---|
| cash and demand deposits | 200 | yes |
| Treasury bills due within 93 days | 700 | yes |
| commercial paper | 110 | no |
| total | 1,010 | 900 |
| coverage of supply | 101 % | 90 % |

The two percentages answer different questions, and the graph keeps them apart: total coverage is a claim the issuer reports, eligible coverage a claim the rule asks for. Which one decides depends on the frame. In the graph, therefore, the choice of rule is an explicit assumption that the eligible-coverage step depends on.

## 4. Issuance: a state machine and its invariants

Issuance is a process: a client initiates a deposit, the deposit settles or is reversed, tokens are minted, tokens are redeemed and burned, and tokens move between chains. The safety property is an invariant over that process: supply never exceeds settled reserves. Invariants over processes are the natural domain of model checking (Clarke, Grumberg & Peled, 1999; Baier & Katoen, 2008). The skill asks the assistant to abstract the issuance rules into an extended finite-state machine for the explicit-state checker shared with the game- and workflow-audit skill (Topal, 2026b). Balances are counted in small units, each external function becomes a transition whose guard copies its `require` statements, and the invariants are declared conditions. The checker explores every reachable configuration breadth-first, so every violation it reports comes with a shortest trace.

Figure 1 shows the model of the worked case. Its variables are the supply, the settled reserves, the deposits in transit, and their sum, called backing. The two invariants express the rule (supply never exceeds settled reserves) and the issuer's own weaker claim (supply never exceeds reserves plus deposits in transit). Box 1 reproduces the checker's report.

*Figure 1. The mint-and-redeem model of USDX (`examples/models/stablecoin-mint.json`), drawn by `model_audit.py`.*

<!-- BEGIN GENERATED: model-stablecoin-mint -->
```mermaid
stateDiagram-v2
    [*] --> operating
    operating --> operating : deposit_initiated [in_transit == 0 and backing < 2] / in_transit += 1, backing += 1
    operating --> operating : deposit_settled [in_transit >= 1] / in_transit -= 1, reserves += 1
    operating --> operating : deposit_reversed [in_transit >= 1] / in_transit -= 1, backing -= 1
    operating --> operating : mint [supply < reserves] / supply += 1
    operating --> operating : fast_mint [in_transit >= 1 and supply < backing] / supply += 1
    operating --> operating : redeem [supply >= 1 and reserves >= 1] / supply -= 1, reserves -= 1, backing -= 1
```
<!-- END GENERATED: model-stablecoin-mint -->

*Box 1. The checker's report on the model.*

<!-- BEGIN GENERATED: audit-stablecoin-mint -->
#### Model audit: USDX mint and redeem

Explored 13 configurations over 1 of 1 declared states.
Observed variable ranges: backing ∈ [0, 2], in_transit ∈ [0, 1], reserves ∈ [0, 2], supply ∈ [0, 2].

2 finding(s): 2 major.

##### 1. [major] Invariant broken: supply never exceeds settled reserves (issue only on receipt of funds)

Invariant inv1 (supply <= reserves) fails in state operating with backing=1, in_transit=1, reserves=0, supply=1.

Shortest trace: `operating —deposit_initiated→ operating —fast_mint→ operating`

Property: Declared invariants must hold in every reachable situation. Fix: Guard the transition that breaks the invariant or correct its effect.

##### 2. [major] Invariant broken: supply never exceeds reserves plus deposits in transit (the issuer's own claim)

Invariant inv2 (supply <= backing) fails in state operating with backing=0, in_transit=0, reserves=0, supply=1.

Shortest trace: `operating —deposit_initiated→ operating —fast_mint→ operating —deposit_reversed→ operating`

Property: Declared invariants must hold in every reachable situation. Fix: Guard the transition that breaks the invariant or correct its effect.
<!-- END GENERATED: audit-stablecoin-mint -->

A model check proves properties of the model, not of the code, and the skill records that limit explicitly. The model's fidelity is an assumption node in the graph, supported by the line of code that the critical guard was copied from. The gap between model and code closes only when a test replays the trace against the real contract on a local chain. The test then becomes the strongest single piece of evidence for the finding.

## 5. The worked case

USDX is a hypothetical dollar coin with the reserves of Table 1 and a minting contract that offers partners a "fast mint". The fast mint accepts a deposit ticket that is open but not yet settled. Its white paper promises that every token is matched by reserves or by a deposit in transit. The skill reaches two conclusions, both with support 0.90 (Table 2).

*Table 2. Conclusions of the USDX audit as computed by `rgraph.py`.*

<!-- BEGIN GENERATED: check-stablecoin-audit -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: USDX is not fully backed by eligible, cash-like reserves: 90 % eligible coverage, a $100M shortfall, although total coverage is 101 % | 0.90 | IN |
| C2: Fast mint issues USDX before the funds arrive, and a reversed deposit leaves those tokens permanently unbacked (confirmed by test) | 0.90 | IN |
<!-- END GENERATED: check-stablecoin-audit -->

The reserve conclusion is that USDX is not fully backed by eligible, cash-like reserves: eligible coverage is 90 %, a shortfall of $100M, although total coverage is 101 %. The strongest objection is that the commercial paper is short-dated and highly rated, and so as good as cash. The graph lets the 101 % total lend this objection some plausibility, through a support edge of weight 0.4. It answers the objection with March 2020, when the commercial-paper market stopped functioning until the Federal Reserve set up a facility to support it (Board of Governors of the Federal Reserve System, 2020). The attribution splits the conclusion's support equally among the assumed frame and the two attested figures (0.28 each), with 0.08 for the answer to the objection. The counterfactual analysis names the same three premises: each, if it failed, would overturn the verdict. The frame matters as much as the figures, which is the point of Section 3.

The issuance conclusion is that fast mint issues tokens before the funds arrive and that a reversed deposit leaves them permanently unbacked. The checker breaks the rule's invariant in two steps and the issuer's weaker invariant in three. A test on a local chain replays the three-step trace. The test carries the largest share of the support (0.67). The fact that answers the partners defence carries 0.15. That defence is the claim that only vetted partners can fast-mint and that they make good on reversals, and it pulls the conclusion down by 0.13 before it is answered. The answer is that nothing in the contract or the operations manual caps or collateralises a partner's exposure: a promise to make good is a credit exposure, not a control. The code fact and the two traces carry 0.07 each. No single premise would overturn this conclusion, because the model check and the test support it independently.

## 6. Discussion

Two features of the method seem worth emphasising. The first is that it makes the frame of a verdict visible. "101 % backed" and "90 % backed" are both true of the same coin on the same day, and an assistant that reports only one of them is answering a question the user may not have asked. The counterfactual analysis turns this into something the user can see. The eligible-coverage verdict would flip if the assumed rule did not apply, and the explanation says so.

The second is the pairing of invariants at two strengths. The issuer's own claim is weaker than the regulatory rule, and the checker shows exactly how much weaker. The rule fails one step earlier than the claim, at the moment of a fast mint, while the claim fails only when a deposit is reversed. This gives the issuer a precise choice. It can mint only on settled deposits, which satisfies both invariants. Or it can accept the regulatory breach, cap and collateralise fast mint, and keep a test that bounds the exposure.

Attestations remain essential, but they speak to a different question. An attestation is a point-in-time report on a statement by management. It does not show the composition between dates, encumbrances it was not asked about, or other liabilities, and the graph records these as gaps rather than letting a clean attestation imply them away.

## 7. Limitations

The issuance model abstracts amounts into units and processes deposits one at a time, so it does not capture concurrency, partial settlements or the timing of cross-chain messages; such features can be added to the model, at the cost of larger state spaces, but each abstraction remains an assumption that a test must close. The reserve analysis is only as good as the report it starts from, and the skill cannot detect misstatement in an attestation. The regulatory summaries were checked against the texts as of the date of this report, and implementing regulations will add detail. The method has not been evaluated empirically. A natural evaluation would replay historical depegs and issuance incidents through the skill and ask whether it identifies, from the information available beforehand, the weaknesses that later mattered. Another would compare its reserve analyses with those of professional analysts.

## 8. Conclusion

Asking whether a stablecoin is backed is asking two questions, one about assets and one about issuance. The skill answers the first by computation under a stated rule and the second by model checking an explicit abstraction, closed by a test. Because both answers live in one argument graph, the explanation shows what each verdict depends on and how it could be overturned.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/stablecoin-audit`; worked case in `examples/stablecoin-audit.md`, model in `examples/models/stablecoin-mint.json`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Baier, C., & Katoen, J.-P. (2008). *Principles of Model Checking*. MIT Press.

Board of Governors of the Federal Reserve System. (2020, March 17). *Federal Reserve Board announces establishment of a Commercial Paper Funding Facility (CPFF) to support the flow of credit to households and businesses* [Press release].

Clarke, E. M., Grumberg, O., & Peled, D. A. (1999). *Model Checking*. MIT Press.

Diamond, D. W., & Dybvig, P. H. (1983). Bank runs, deposit insurance, and liquidity. *Journal of Political Economy, 91*(3), 401–419.

European Union. (2023). Regulation (EU) 2023/1114 of the European Parliament and of the Council of 31 May 2023 on markets in crypto-assets.

Gorton, G. B., & Zhang, J. Y. (2023). Taming wildcat stablecoins. *University of Chicago Law Review, 90*(3).

Klages-Mundt, A., Harz, D., Gudgeon, L., Liu, J.-Y., & Minca, A. (2020). Stablecoins 2.0: Economic foundations and risk-based models. In *Proceedings of the 2nd ACM Conference on Advances in Financial Technologies (AFT '20)* (pp. 59–79).

Liu, J., Makarov, I., & Schoar, A. (2023). *Anatomy of a run: The Terra Luna crash* (NBER Working Paper No. 31160). National Bureau of Economic Research.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Topal, S. (2026b). *Finding Soft-Locks and Unsound Workflows: Explicit-State Model Checking as an Explainable Reasoning Skill* (Technical Report SRS-2026-07). İzmir Demokrasi University.

United States Congress. (2025). *Guiding and Establishing National Innovation for U.S. Stablecoins Act (GENIUS Act)*, S. 1582, 119th Congress, signed into law on 18 July 2025.

## How to cite

```bibtex
@techreport{topal2026stablecoin,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Is It Really Backed? An Explainable Audit Method for Stablecoins Combining Reserve Analysis and Model Checking},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-11},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
