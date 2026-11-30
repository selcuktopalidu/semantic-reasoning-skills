---
name: public-law-reasoning
description: Constitutional and human-rights reasoning shown as a semantic reasoning graph. Fixes the jurisdiction and the text in force, then tests a law, regulation or state measure against fundamental rights step by step (scope of the right, interference, legal basis and its quality, legitimate aim, suitability, necessity and less restrictive alternatives, balancing with Alexy's weight formula, protection of the essence, equality), alongside the hierarchy of norms, separation of powers, legal certainty and emergency powers. Uses the Turkish Constitution, the European Convention on Human Rights and Strasbourg case law, the EU Charter and comparative doctrine, grades open-textured judgements explicitly, and puts the state's strongest justification in the graph as an objection to be answered. Returns a Mermaid graph and an account of how and why the conclusion follows. Use it for constitutional review, rights analysis, legislative drafting and policy assessment, even without a request for a graph. Not legal advice.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Public-law reasoning

Reason about the powers of the state and the rights of the people it governs as a constitutional court would: identify the right and the interference, then make the state justify it stage by stage. Each stage is a premise that can fail, so the graph shows exactly where a measure stands or falls. The method is in `references/public-law.md`; general legal method (norm structure, interpretation, conflicts, proof) is in `references/legal-methods.md`.

## Fix the frame first

Jurisdiction and forum (constitutional court, Strasbourg, ordinary courts, a legislative committee); the measure under review and its exact text; the version in force at the relevant date; who bears the burden; what the user wants (a prediction of a court's ruling, a drafting opinion, a policy assessment).

## Method

1. **Sources and hierarchy.** Constitution, ratified treaties (Turkey Art. 90(5): rights treaties prevail over conflicting statutes), statutes, regulations; which body may set aside which norm.
2. **Right and scope.** Which right is engaged, and does the conduct fall within it?
3. **Interference.** Bans, conditions, sanctions afterwards and chilling effects all count.
4. **Limitation clause.** By law, of sufficient quality (accessible, foreseeable, with safeguards); a listed legitimate aim (Turkey Art. 13 and the right's own article; ECHR Arts. 8–11(2); EU Charter Art. 52(1)).
5. **Proportionality.** Suitability; necessity, listing less restrictive alternatives and asking whether they would serve the aim almost as well; balancing, making the weights explicit with Alexy's weight formula; protection of the essence.
6. **Equality, legal certainty, separation of powers, emergencies** where they arise.
7. **Case law.** Cite courts, dates and numbers; distinguish facts; mark anything unverified.
8. **Conclusion and remedy.** Compatible or not, with confidence; the remedy (annulment, finding of violation, redrafting) and the least restrictive version of the measure that would pass.

## Graph roles

Use `role`: `right`, `measure`, `limitation_clause`, `aim`, `suitability`, `necessity`, `balancing`, `essence`, `alternative`, `remedy`. Each stage of the test is its own step with a `why`; graded stages carry μ; the state's best justification is an `objection` to the finding of a violation.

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

Not legal advice: name the questions that need a lawyer and the deadlines that may run. Never invent articles, judgments or quotations; cite what you can verify and mark the rest. Present contested political questions evenly: the method decides structure, not which side is right where the law is open.

## Files

`references/public-law.md` (sources, constitutional review, rights analysis, limitation clauses, proportionality and the weight formula, equality, legality, emergencies, comparative notes, checklist); `references/legal-methods.md` (norm structure, interpretation, conflicts of norms, proof, argumentation schemes, administrative review, citation hygiene); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
