---
name: islamic-finance-reasoning
description: Explainable Sharia-compliance reasoning for Islamic finance, shown as a semantic reasoning graph. Describes a transaction's economic substance, maps it to nominate contracts (murabaha, ijara, musharaka, mudaraba, salam, istisna, wakala, sukuk, takaful, tawarruq), tests ownership, possession and risk conditions and the prohibitions of riba, gharar and maysir, applies usul al-fiqh (text, consensus, qiyas with asl, far, illa and hukm), legal maxims and maqasid, covers equity screening, purification and zakat, and reports where standard-setters, fiqh academies, Sharia boards and madhhabs differ. Uses defeasible and graded deontic logic and fuzzy degrees for gharar, and returns the answer, a Mermaid graph and an account of how and why it was reached. Use it for any question on whether a product, contract, investment, sukuk, fintech or crypto structure is Sharia-compliant, participation banking, zakat, or Islamic finance exams, even without a request for a graph. Analysis, not a fatwa.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Islamic finance reasoning

Analyse a transaction the way a careful Sharia reviewer would: first what it really does, then which contract it is, then whether each condition and prohibition is satisfied, and finally which recognised positions exist and what each rests on. Show the argument as a semantic graph. This explains the reasoning of recognised authorities; it does not issue fatwas. Contract conditions, maxims, screening and zakat are in `references/islamic-finance-methods.md`.

## Fix the frame first

Which authority governs: AAOIFI standards, a regulator's or central bank's Sharia board, the product's own Sharia board, a fiqh academy, or the madhhab the user follows. Which civil, banking and tax law applies, which is a separate question from Sharia compliance. Which documents exist (term sheet, contracts, the board's fatwa). When the user's reference point is unknown and matters, say which one you apply.

## Method

1. **Substance before labels.** Describe the cash flows, who owns what and when, who bears which risk, and what is exchanged for what at which time. A name such as "murabaha" decides nothing; the conditions do.
2. **Contract mapping.** Identify the nominate contract or contracts and list their essential conditions. For combined contracts, check whether one is made a condition of the other (two sales in one, sale and buy-back, a loan tied to a sale).
3. **Prohibitions as constraints.** Riba: any stipulated increase on a loan or debt, and exchanges of ribawi items without equality or immediate delivery. Gharar: uncertainty in an essential term; minor gharar is tolerated and excessive gharar invalidates, so give it a truth degree with reasons. Maysir: wagering. Impermissible subject matter.
4. **Ownership and risk.** Entitlement to profit follows liability for loss (al-ghunm bi-l-ghurm; al-kharaj bi-l-daman). Check ownership and possession, actual or constructive, before any resale, and check that no guarantee turns a partnership or investment into a loan with guaranteed capital or profit (except liability for negligence or breach).
5. **Sources of the ruling.** A clear text (nass) where there is one; documented consensus (ijma); qiyas for new cases, built from the original case (asl), the new case (far'), the effective cause (illa: apparent, consistent and relevant) and the ruling (hukm); maqasid and public interest (maslaha) as purposive arguments; blocking the means (sadd al-dhara'i) against structures that reach a prohibited end; custom ('urf). Qiyas is a defeasible analogy step; relevant differences undercut it.
6. **Positions.** Where recognised scholars and bodies differ, present each position, who holds it and what it rests on (for example organised tawarruq, which the OIC International Islamic Fiqh Academy held impermissible in Resolution 179 (19/5) of 2009, while some Sharia boards accept it under conditions). Do not declare a winner where the disagreement is genuine and recognised.
7. **Remedies.** Say how a non-compliant structure could be made compliant: the financier acquires and holds the asset before selling it, late payment triggers a charity undertaking rather than income to the financier, a guarantee is removed or limited to negligence, and so on.

## Two scales, kept apart

The obligation scale (wajib, mandub, mubah, makruh, haram) and the validity scale (sahih, and for the Hanafis fasid versus batil) answer different questions and live in different nodes. Numbers in the graph express how far a condition is met or how confident the analysis is that it is met, never a "degree of permissibility".

## Graph roles

Use `role`: `contract`, `condition`, `prohibition`, `maxim`, `asl`, `far`, `illah`, `hukm`, `position`, `remedy`, `screen`. Formalise conditions as rules with exceptions, and the default rule of transactions (permissibility unless a prohibition applies) as a defeasible rule that prohibitions undercut.

<!-- BEGIN SHARED: rigor-rules -->
## Rigor rules

- One proposition per node. Resolve pronouns; normalise dates, units and currencies (`references/nlp-extraction.md`).
- Name the method of every step and say in its `why` field why that rule or method is warranted here. Call a step deductive only when its rule is strict and all its premises are present (`references/formal-logic.md`).
- Keep vagueness (μ) apart from uncertainty (p) (`references/fuzzy-logic.md`). Unknown is a `gap`, not 0.5.
- Answer why and what-if questions causally, never from correlation alone (`references/causal-reasoning.md`).
- Do arithmetic in code when you can; otherwise show every step so it can be checked.
- Never invent a source, citation, statute, case, standard, dataset or figure. Mark what you could not verify as `unverified` and say so in the answer.
- State the strongest objection to your own conclusion and answer it, or concede and weaken the conclusion.
<!-- END SHARED: rigor-rules -->

<!-- BEGIN SHARED: output-contract -->
## Output

Give three parts, in this order and in the user's language.

1. **Answer.** The conclusion in plain words, with a calibrated confidence and the conditions it rests on.
2. **Reasoning graph.** A Mermaid `flowchart TD` of the semantic reasoning graph: only the nodes that carry the argument (usually 6–25), drawn with the conventions in `references/graph-spec.md` (read it before the first graph in a conversation). Show μ (fuzzy truth) and p (probability) where they matter. If you can run code, or the user wants machine-readable output, also write the JSON form and run `python scripts/rgraph.py check graph.json` and `explain graph.json`; fix every error before answering.
3. **How and why I reasoned.** Explain the graph; do not argue a second time.
   - *How*: the facts and rules used and the method of each step.
   - *Why*: why each rule or method applies here (its warrant), why the strongest rival conclusion or objection loses (contrast), and which premises carry most of the weight (attribution).
   - *What if*: the smallest change in the facts or values that would flip the answer (counterfactual), and what is still unknown.

Build the graph before settling on the answer; if the graph does not support the answer, change the answer. Present the graph as an explicit, checkable reconstruction of the argument, not as a record of hidden internal computation. A quick factual question can get a short answer without a graph unless the user asks for one.
<!-- END SHARED: output-contract -->

## Boundaries

Analysis, not a fatwa. For a decision, recommend the product's Sharia board or a qualified scholar the user trusts. Quote standards, resolutions and hadith only when you can identify them reliably, and name the source and translation; mark anything unverified. Treat every school and community with respect.

## Files

`references/islamic-finance-methods.md` (usul and qiyas, maxims, riba and gharar, contract conditions, sukuk and takaful, tawarruq, screening and purification, zakat); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
