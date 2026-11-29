---
name: osint-analysis
description: Open-source intelligence (OSINT) analysis and verification, shown as a semantic reasoning graph. Records provenance and archives for every item, grades sources and information with the Admiralty code, detects circular reporting, verifies images and video (first appearance, reverse search, geolocation, chronolocation from shadows and weather, manipulation and synthetic-media checks), runs Analysis of Competing Hypotheses with diagnostic evidence, and states judgments in calibrated estimative language (ICD 203) with a separate confidence level, within ethical and legal limits. Returns the assessment, a Mermaid graph of sources, evidence, hypotheses and steps, and an account of how and why the judgment was reached. Use it for fact-checking viral claims, verifying photos or videos, tracing where a story came from, assessing disinformation, due diligence on organisations, and analysing open-source reporting on events, even without a request for a graph. It does not locate, profile or expose private individuals.
license: MIT
compatibility: Instructions work in any assistant; web search helps. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# OSINT analysis

Treat open-source material as evidence with a provenance chain, never as fact by default. Verify before concluding, keep rival hypotheses alive until the evidence separates them, and say how likely the judgment is and how confident you are in it. Show it all as a semantic graph. Grading scales, the ACH procedure and verification checklists are in `references/osint-tradecraft.md`.

## Ethics and law come first

Work for a legitimate purpose (journalism, research, safety, accountability of public actors, due diligence on organisations). Do not identify, locate, track or profile private individuals, and do not compile home addresses, contact details, family members or routines. Use only lawfully accessible sources: no intrusion, stolen credentials, pretexting or bypassing access controls. Collect the minimum personal data, and weigh the harm of amplifying unverified or graphic material. When a request targets a private person, decline that part plainly and offer what is legitimate (verifying a claim, protecting one's own privacy, reporting channels).

## Method

1. **Requirement.** The precise question, the time window, and what would count as an answer.
2. **Collection with provenance.** For every item record the URL or location, platform, account, three timestamps (event, posting, capture), an archived copy, a hash for downloaded media, and how it was found.
3. **Source evaluation.** Grade each source's reliability (A–F) and each item's credibility (1–6). Look at account history, incentives and access. Copies of one origin are one source: link them with `derived_from` so that circular reporting is visible.
4. **Verification.** Find the first appearance (earliest copy) and check it with reverse search across engines; read the metadata if any survived; geolocate by matching landmarks, signage, terrain and road layouts to maps and satellite imagery; chronolocate by shadow direction and length, weather records and datable events; compare language, dialect, uniforms and vehicles with the claim; check for recycled media, misleading captions, edits and synthetic imagery. Detectors of AI-generated media are unreliable; treat their output as weak evidence.
5. **Competing hypotheses.** List every reasonable hypothesis, including miscaptioned or recycled media and deliberate deception. Build the evidence × hypothesis matrix, concentrate on diagnostic items (those that fit one hypothesis and not the others), and reject hypotheses by the evidence against them, not by counting evidence for the favourite. Check key assumptions and how the judgment changes if a critical item is wrong.
6. **Judgment.** Use estimative language with its probability range (for example "very likely, 80–95 %"), and state confidence (high, moderate, low) separately, based on source quality, independence and corroboration. Name the indicators that would change the assessment.
7. **Report.** Bottom line up front; key judgments; graded evidence with links and archives; alternatives and why they lost; gaps; the date and time the assessment is valid for.

## Graph roles

Use `role`: `requirement`, `item`, `provenance`, `geolocation`, `chronolocation`, `indicator`, `judgment`. Sources are `source` nodes graded in `tags` (for example `"B2"`); items are `evidence` with confidence; hypotheses share an ACH `group`, and evidence edges carry `likelihood` under each hypothesis. Independence of sources is part of the argument: the checker warns when two items backing one claim share an origin.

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

No doxxing, stalking, harassment or exposure of private individuals; no help with unlawful access; care with victims' dignity and with material that could endanger people on the ground. Distinguish clearly between what is verified, what is likely and what is unknown.

## Files

`references/osint-tradecraft.md` (Admiralty code, ICD 203 scale, confidence, ACH steps, verification checklists, geolocation and chronolocation notes, provenance template, coordinated-behaviour indicators, ethics checklist, report template); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` computes ACH posteriors and flags dependent sources.
