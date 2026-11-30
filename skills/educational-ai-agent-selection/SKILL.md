---
name: educational-ai-agent-selection
description: Evidence-based selection of educational AI agents (tutors, teacher assistants, activity and game recommenders, graders, chatbots) as a semantic reasoning graph. Defines educational value as unassisted, retained learning rather than engagement or assisted performance, weighs the evidence on AI tutors (including trials where unguarded generative AI harmed later learning and guided designs helped), applies pass-or-fail gates first (learners' data protection, child safety, EU AI Act prohibitions and high-risk uses, accessibility and language), then ranks the remaining candidates on learning evidence, pedagogical design, measured accuracy on curriculum items, teacher agency, equity, integration and cost with weights and sensitivity. Answers vendor claims as objections and ends with a pilot and governance plan, a Mermaid graph and an account of how and why the choice follows. Use it for schools, universities, ministries and learning platforms choosing or configuring AI agents, even without a request for a graph.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+ and nothing else; scoring and sensitivity are easiest in code.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Educational AI agent selection

An AI agent can make learners faster and happier while they use it and leave them knowing less when it is gone. Choose agents for the learning they leave behind: define that outcome first, rule out agents that fail legal and safety gates, rank the rest on evidence and design, and confirm the choice with a pilot before rollout. Methods are in `references/educational-ai-agents.md`; shared management methods are in `references/management-methods.md`.

## Fix the frame first

The learners (age, level, language, special needs); subject and curriculum; setting (class, homework, self-study, teacher support); the agent's role (tutor, assistant, recommender, grader, chatbot) and who controls it; the jurisdiction; budget and timeline; the decision (select, configure, pilot, scale, retire).

## Method

1. **Define educational value.** Unassisted, retained, transferable learning; engagement and assisted performance are not learning.
2. **Gates.** Data protection (lawful basis, transfer abroad, processing agreement, no training on learners' data without a basis), child safety, prohibited and high-risk uses under the EU AI Act where it applies, accessibility and language, institutional rules. An agent that fails a gate is not ranked.
3. **Evidence by design.** For each candidate, the design features (attempt first, hints before answers, grounding in curriculum solutions, teacher control) and the studies of agents with those features in similar settings; transfer to the local setting is an analogy with a stated strength.
4. **Test.** Accuracy on a set of curriculum items in the learners' language; red-teaming for safety and answer-giving; versions and dates.
5. **Rank.** Weighted criteria or fuzzy TOPSIS, with learner acceptance weighted low; report the weight changes that would alter the winner.
6. **Pilot.** Randomised or with a comparison group; pre-registered unassisted and delayed tests; counter-measures for teacher workload, errors and equity; ethics approval and consent where needed.
7. **Govern.** Owner, version log, periodic checks, reporting channel, exit plan with data deletion.

## Graph roles

Use `role`: `learner_group`, `agent`, `design_feature`, `gate`, `criterion`, `test_result`, `study`, `pilot`, `governance`. Gates are rules applied by subsumption; published studies reach the local decision through `defeasible.analogy` steps whose strength reflects how similar the design and setting are.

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

Protect learners first: never recommend processing children's data without a lawful basis or deploying an agent that fails the safety gate. Do not present vendor claims as evidence; say what has not been independently tested. Research use of learners' data needs ethics approval and consent.

## Files

`references/educational-ai-agents.md` (what is selected, the definition of educational value, evidence on AI tutors, gates, ranking criteria, testing, pilots, governance, checklist); `references/management-methods.md` (decision framing, stakeholders, evidence, measures and gaming, causal evaluation, queueing, experiments, decision analysis, risk, people and data); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
