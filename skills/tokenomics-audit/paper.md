# Supply, Dilution and Incentives: An Explainable Tokenomics Audit Skill

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-13 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

The economics of a crypto token can usually be judged with arithmetic that fits on a page: how much supply exists and how much is still to come, who receives it and when, and whether the yield holders are offered comes from revenue or from new tokens. The arithmetic is often skipped. Where it is done, the judgements it supports are vague: an overhang is "large", a yield "unsustainable", a distribution "concentrated". This report presents an open Agent Skill that makes both parts explicit. Supply metrics, unlock overhangs and the split of staking yield into real yield and dilution are computed in code from dated, sourced figures. Vague judgements are graded against membership functions stated in advance. Rules of thumb become graded rules with a stated reliability, and objections that the evidence answers only in part keep a measured share of their force. The result is a semantic reasoning graph whose explanations say which figures a verdict rests on, how strongly, and what would overturn it. In the worked case, a hypothetical token advertises a 40 % staking yield of which three quarters is dilution, and unlocks two and a half times its float within eighteen months.

**Keywords:** tokenomics; token supply; vesting; staking yield; dilution; fuzzy sets; weighted argumentation; explainable AI; large language models

---

## 1. Introduction

Token economies are designed in documents before they exist in code: a white paper, an allocation table, a vesting schedule, a staking page. Each promises something to holders, and each can be checked. Academic work has clarified what gives a token value. Catalini and Gans (2020) set out what a blockchain changes economically, by lowering the costs of verification and of networking. Cong, Li and Wang (2021) model how adoption and the token's use determine its price. Howell, Niessner and Yermack (2020) study how token sales finance young ventures. At the other end, studies of Ponzi schemes deployed on Ethereum (Bartoletti, Carta, Cimoli & Saia, 2020) and of wash trading on unregulated exchanges (Cong, Li, Tang & Yang, 2023) document how token designs and markets can transfer value from later participants to earlier ones.

Between theory and fraud lies the ordinary case: a token whose design is not fraudulent but whose promises do not add up, in ways a holder could see with a calculator. A language-model assistant asked to review such a design often produces a balanced summary of "pros and cons" without doing the arithmetic. The skill presented here does the arithmetic first and lets the judgement follow from it, in a semantic reasoning graph (Topal, 2026a) that keeps the figures, the definitions and the arguments apart.

## 2. Three questions and their arithmetic

The skill organises the audit around three questions: where the value promised to holders comes from, who receives new supply and when, and whether the contracts enforce what the documents say.

The second question is answered by supply arithmetic. Market capitalisation multiplies the price by the circulating supply; fully diluted value multiplies it by the maximum supply; the difference is supply that has not yet reached the market. That difference is a schedule to be examined, not a valuation. The vesting terms say when each tranche arrives. Its size relative to today's float, and relative to the volume the market trades, says how much pressure its arrival may bring. The recipients' cost basis says how willing they will be to sell.

The first question turns on an identity that advertised yields often obscure. A staking yield paid in newly issued tokens is not income: it transfers value from holders who do not stake to those who do. If C tokens circulate and E are issued to stakers in a year, a holder who does not stake ends the year with the same tokens and a share smaller by the factor C ÷ (C + E). Only revenue that is actually distributed is income, and the skill calls the corresponding rate the real yield. The ratio of the value of emissions to revenue then says how much more the protocol pays out than it earns.

The third question is answered by reading the contracts. The skill checks the cap, the mint roles, the emission parameters and who may change them, the vesting contracts, transfer taxes, liquidity locks and upgradeability. Any difference between code and documents is a finding in itself.

## 3. Vague judgements, stated in advance

Most conclusions of a tokenomics review use vague predicates. Fuzzy set theory (Zadeh, 1965) offers a way to use them without pretending they are crisp. A predicate such as "large overhang" is given a membership function, and the degree to which a token satisfies it is computed rather than asserted. The skill asks the assistant to state the function before applying it, in a definition node of the graph, so that a reader can see where the vagueness lies and disagree with it there. For the overhang, a starting point is to measure the unlocks due within eighteen months as a multiple u of today's float, with membership 0 up to u = 0.25 and rising linearly to 1 at u = 1. Once the function is fixed, grading is arithmetic, and the step that performs it is a computation.

Rules of thumb are handled differently. "Large unlocks to holders who paid little bring selling pressure" is a graded rule, not a law: it fires to the degree that its antecedent holds, and no further than its own reliability. In the graph it is a fuzzy-rule step with a strength below 1. Objections receive the same care. The claim that insiders "may hold rather than sell" is not refuted by showing that nothing stops them from selling; it is only weakened. Weighted argument systems (Dunne, Hunter, McBurney, Parsons & Wooldridge, 2011) give attacks a weight, and the skill uses one so that the part of an objection that survives remains in the conclusion's value.

Where several tokens are compared on several criteria, the same membership functions feed a fuzzy multi-criteria ranking such as fuzzy TOPSIS (Chen, 2000), described in the shared method files.

## 4. The worked case

NMB is a hypothetical token. At the snapshot its maximum supply is 1,000 million, 120 million circulate, and the price is $0.50. Team and investors hold 300 million tokens on a six-month cliff followed by twelve months of linear release. Staking advertises 40 % a year: 30 % paid in new tokens and 10 % from fees. Sixty million tokens are staked, and fees came to $3.0 million over the past year, all distributed to stakers. Table 1 gives the arithmetic as the skill computes it.

*Table 1. Supply and yield arithmetic for NMB.*

| quantity | computation | result |
|---|---|---|
| market capitalisation | 120M × $0.50 | $60M |
| fully diluted value | 1,000M × $0.50 | $500M |
| unlocks within 18 months, as a multiple of float | 300M ÷ 120M | u = 2.5 |
| monthly unlock after the cliff | 25M ÷ 120M | 21 % of float |
| membership in "large overhang" | min(1, max(0, (u − 0.25) ÷ 0.75)) | 1.0 |
| emissions to stakers | 0.30 × 60M | 18M tokens, $9M a year |
| emissions ÷ revenue | $9M ÷ $3M | 3 |
| real yield | $3M ÷ (60M × $0.50) | 10 % |
| share kept by a holder who does not stake | 120 ÷ (120 + 18) | 0.87 |

Two conclusions follow. The first is that three quarters of the advertised yield is dilution, not income. The real yield is 10 %, emissions are worth three times revenue, and a holder who does not stake loses 13 % of their share a year from emissions alone. It is an identity applied to the figures, so its support is 1.00. The second is that the unlocks will put heavy selling pressure on the token over the next eighteen months. It passes through the graded overhang (μ = 1.0), a graded rule of strength 0.9, and the objection that insiders may hold (μ 0.4). That objection is answered with weight 0.75 by the fact that released tokens carry no further restriction. The second conclusion's support is 0.75. Box 1 reproduces the explanation that `rgraph.py` computes from the graph.

*Box 1. Attribution, contrast and counterfactuals for the NMB audit, computed from `examples/graphs/tokenomics-audit.json`.*

<!-- BEGIN GENERATED: xai-tokenomics-audit -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C2 (0.75, against 0.00 with no premise established; Shapley values):
  - F1 +0.39 — Snapshot of 1 Nov 2026: max supply 1,000M NMB, circulating 120M, price $0.50
  - F2 +0.39 — Vesting: 300M team and investor tokens, a 6-month cliff, then linear release over 12 months (25M a month)
  - X1 -0.06 — Insiders may hold their tokens rather than sell
  - E1 +0.04 — Released tokens carry no further lockup or sale restriction (vesting contract and token terms)
- C1 (1.00, against 0.00 with no premise established; Shapley values):
  - F1 +0.33 — Snapshot of 1 Nov 2026: max supply 1,000M NMB, circulating 120M, price $0.50
  - F3 +0.33 — Staking advertises 40 % a year: 30 % paid in newly minted NMB and 10 % from fees; 60M NMB, half the float, is staked
  - F4 +0.33 — Fee revenue of $3.0M over the last 12 months, all distributed to stakers

**Why this conclusion and not the alternative (contrast).**
- C2 (0.75) rather than objection X1 (0.25) against C2: it is answered by E1.

**Smallest change that would flip it (counterfactual).**
- C2 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if F2 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F3 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if F4 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-tokenomics-audit -->

The attribution separates the two kinds of conclusion clearly. The dilution verdict rests in equal parts on three stated figures, and the counterfactual analysis names each of them, since the identity does the rest. The selling-pressure verdict rests on the supply snapshot and the vesting schedule. The objection pulls it down by 0.06, and the partial answer to the objection lifts it by 0.04. What survives of the objection, 0.25, is what the conclusion's 0.75 leaves open. The missing evidence that would sharpen it, order-book depth and traded volume, appears in the graph as a gap.

## 5. Discussion

The method's main virtue is that it moves disagreement to places where it can be settled. A reader who thinks the overhang is not "large" must say which anchor of the membership function is wrong; a reader who thinks the yield is sustainable must dispute a figure or the identity. Neither can simply assert a different impression. The graph also distinguishes conclusions that are certain given their figures from conclusions that rest on rules of thumb. Summaries that mix the two invite the reader to treat a calculation as an opinion, or an opinion as a calculation.

The comparison with the economics literature is instructive. Models of token value explain why a token can be worth something when it is needed for a platform's use. The audit asks a narrower and more practical question: whether the promises made to holders today are paid out of earnings or out of dilution, and how much supply is waiting to arrive. A token can be well designed in the first sense and still fail the second test, and holders deserve to know which.

## 6. Limitations

The analysis rests on a snapshot. Prices, circulating supply and revenue change, and the conclusions should be recomputed when they do. The membership functions are judgements; the skill makes them explicit but cannot make them right, and different reviewers will reasonably choose different anchors. Market effects of unlocks depend on liquidity, hedging and the holders' intentions, which are rarely observable, so the selling-pressure conclusion is deliberately graded rather than crisp. The skill does not predict prices and gives no investment advice. It has not been evaluated empirically. Natural evaluations would compare its verdicts on past token launches with their subsequent supply and price histories, and would ask whether readers given the graph locate the reasons for a verdict more accurately than readers given a prose summary.

## 7. Conclusion

Token economics rewards arithmetic and punishes impressions. A skill that computes the arithmetic in code, states its vague predicates before using them, and carries objections at their measured strength gives holders and reviewers an argument they can check figure by figure.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/tokenomics-audit`; worked case in `examples/tokenomics-audit.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Bartoletti, M., Carta, S., Cimoli, T., & Saia, R. (2020). Dissecting Ponzi schemes on Ethereum: Identification, analysis, and impact. *Future Generation Computer Systems, 102*, 259–277.

Catalini, C., & Gans, J. S. (2020). Some simple economics of the blockchain. *Communications of the ACM, 63*(7), 80–90.

Chen, C.-T. (2000). Extensions of the TOPSIS for group decision-making under fuzzy environment. *Fuzzy Sets and Systems, 114*(1), 1–9.

Cong, L. W., Li, X., Tang, K., & Yang, Y. (2023). Crypto wash trading. *Management Science, 69*(11).

Cong, L. W., Li, Y., & Wang, N. (2021). Tokenomics: Dynamic adoption and valuation. *The Review of Financial Studies, 34*(3), 1105–1155.

Dunne, P. E., Hunter, A., McBurney, P., Parsons, S., & Wooldridge, M. (2011). Weighted argument systems: Basic definitions, algorithms, and complexity results. *Artificial Intelligence, 175*(2), 457–486.

Howell, S. T., Niessner, M., & Yermack, D. (2020). Initial coin offerings: Financing growth with cryptocurrency token sales. *The Review of Financial Studies, 33*(9), 3925–3974.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Zadeh, L. A. (1965). Fuzzy sets. *Information and Control, 8*(3), 338–353.

## How to cite

```bibtex
@techreport{topal2026tokenomics,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Supply, Dilution and Incentives: An Explainable Tokenomics Audit Skill},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-13},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
