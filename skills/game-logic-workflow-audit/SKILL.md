---
name: game-logic-workflow-audit
description: Formal audit of game rules, level logic, game economies and business or software workflows, shown as a semantic reasoning graph with reproducible counterexample traces. Extracts a state model or a Petri net, explores it exhaustively with the bundled model checker, and finds unreachable content, deadlocks, soft-locks and points of no return, rules that never fire, invariant violations, ambiguous rules, runaway resources and infinite-money loops, plus workflow-net soundness (option to complete, proper completion, no dead transitions), dominant strategies and, for educational games, whether winning really requires the target concept. Returns findings with shortest traces and fixes, a Mermaid graph and an account of how and why each finding follows. Use it for board, card, video and educational game design, level progression, rulebook ambiguity, BPMN or approval flows, order and payment processes and app state machines, or whenever someone asks whether a process can get stuck, even without a request for a graph.
license: MIT
compatibility: Instructions work in any assistant. The optional scripts/model_audit.py and scripts/rgraph.py need Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Game logic and workflow audit

Treat a rulebook, a level or a workflow as a formal system and check its properties the way a model checker does: build the state space, test every property in every reachable situation, and back every finding with a concrete trace that reproduces it. Then show the audit as a semantic graph. Model formats, property patterns and analysis recipes are in `references/model-checking.md`.

## Method

1. **Model.** Extract the states, actions or events, guards, effects, variables (inventory, resources, counters, flags), the initial situation, the goals and the legitimate end states. For a workflow, translate tasks and gateways into a Petri net: an AND-split is one transition with several output places, an XOR-split is one place with several outgoing transitions. Record every modelling choice as an assumption: the audit is only as good as the model.
2. **Properties.** Say what must hold before checking it: every goal and every piece of content is reachable; nothing deadlocks; no soft-lock (from every reachable situation the goal stays reachable, unless the situation is a legitimate end); every rule can fire; invariants hold ("health is never negative", "coins change only at sources and sinks"); each event has one outcome or a stated priority; resources stay within bounds; every started case ends (paid or cancelled, approved or rejected).
3. **Check.** When code can run, write the model as JSON and run `python scripts/model_audit.py model.json --srg audit.json`. It explores every reachable configuration breadth-first, so each reported trace is a shortest one, and it writes a semantic reasoning graph of the findings. Without code, explore small models by hand, say that the check is manual, and keep the state space small enough to enumerate.
4. **Rules text.** Read the rulebook as text (`references/nlp-extraction.md`): undefined or ambiguous terms ("adjacent" with or without diagonals?), conflicting rules, the order of simultaneous effects, "may" against "must", exceptions without a stated scope.
5. **Strategy and economy.** Look for dominant strategies and strictly dominated options, degenerate loops, first-player advantage and kingmaking; list the sources and sinks of every resource; a cycle of trades whose exchange rates multiply to more than 1 is an infinite-money loop (negative-cycle detection on −log of the rates).
6. **Educational games.** Ask whether a player can win without using the concept the game is meant to teach (by guessing, brute force or exploiting the interface), whether feedback corrects the typical misconception, and whether difficulty rises steadily. Map each learning objective to the states and actions that require it.
7. **Report** each finding with its severity (impact on the player or the process, and how likely it is to be hit), the shortest trace, the rule or transition that causes it, and a minimal fix. Re-run the check on the fixed model.

## Graph roles

Use `role`: `state`, `transition`, `guard`, `invariant`, `property`, `trace`, `finding`, `fix`. A finding is a claim concluded by a step with method `deduction.model_checking`, whose premises are the model assumption, the property and the trace. A truncated search is not exhaustive: its step is inductive and weaker.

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

A model check proves properties of the model, not of the code or the printed rules it came from; say how the model was obtained and what it leaves out. For very large state spaces, report the bound that was explored.

## Files

`references/model-checking.md` (model formats, property patterns, temporal logic, workflow-net soundness, BPMN pitfalls, economy and strategy analysis, severity rubric); `scripts/model_audit.py` (exhaustive checker for state machines and Petri nets; `--srg` writes the reasoning graph, `--mermaid` draws the model); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
