# Model checking for games and workflows

## Contents
1. Model formats for scripts/model_audit.py
2. Property patterns
3. Temporal logic in one page
4. Workflow nets and soundness
5. BPMN pitfalls and their Petri-net form
6. Soft-locks: a taxonomy
7. Economies, exploits and strategy
8. Educational games
9. Severity and the finding template

## 1. Model formats

**Extended state machine (`"kind": "efsm"`).**

```json
{
  "kind": "efsm",
  "name": "Vault level",
  "initial": "start",
  "variables": {"keys": 0, "key_taken": false, "artifact": false},
  "bounds": {"keys": [0, 3]},
  "goals": ["exit"],
  "goal_condition": [["artifact", "==", true]],
  "terminal": ["game_over"],
  "transitions": [
    {"id": "t1", "from": "start", "to": "hall", "event": "enter"},
    {"id": "t2", "from": "hall", "to": "hall", "event": "pick_key",
     "guard": [["key_taken", "==", false]], "effect": [["keys", "+=", 1], ["key_taken", "=", true]]}
  ],
  "invariants": [{"id": "inv1", "text": "keys never negative", "condition": [["keys", ">=", 0]]}],
  "max_states": 200000
}
```

Guards and invariants are conjunctions of `[variable, op, value]` with op in `== != < <= > >=`; effects are applied in order with op in `= += -=`; a value may be `{"var": "other"}`. Model a disjunction as two transitions. `terminal` lists legitimate end states besides the goals (a "game over" screen is an end, not a soft-lock). `bounds` turn runaway resources into findings and keep the search finite. Optional `states` declares states so that unreachable ones are reported.

**Petri net (`"kind": "petri"`).**

```json
{
  "kind": "petri",
  "name": "Order process",
  "places": ["i", "p1", "p2", "o"],
  "transitions": [
    {"id": "t1", "label": "receive order", "in": {"i": 1}, "out": {"p1": 1, "p2": 1}},
    {"id": "t2", "label": "ship", "in": {"p1": 1, "p2": 1}, "out": {"o": 1}}
  ],
  "initial": {"i": 1},
  "final": {"o": 1},
  "max_tokens": 50
}
```

Arc weights are positive integers. The checker reports the soundness conditions of §4 and places that exceed `max_tokens`.

## 2. Property patterns

Following the specification patterns of Dwyer, Avrunin and Corbett: **absence** (P never happens), **universality** (P always holds), **existence** (P eventually happens), **response** (every P is followed by Q), **precedence** (Q only after P), each within a scope (globally, before R, after Q, between Q and R). Most game and workflow requirements are one of these. Write the requirement in words, name the pattern, then check it.

## 3. Temporal logic in one page

LTL over traces: G p (always), F p (eventually), X p (next), p U q (p until q). CTL over the branching state space: AG, EF, AF, EG. "No soft-lock" is the CTL property AG EF goal: in every reachable state the goal is still possible. "Every order ends" is AG (started → AF ended). Safety properties have finite counterexamples (a trace to a bad state); liveness properties have lasso-shaped counterexamples (a trace to a loop that never reaches the good state).

## 4. Workflow nets and soundness

A workflow net has one source place i, one sink place o, and every node on a path from i to o. It is sound (van der Aalst) when, starting from one token in i: (1) **option to complete** — from every reachable marking the marking with one token in o is reachable; (2) **proper completion** — when o is marked, no other place holds a token; (3) **no dead transitions** — every transition can fire in some reachable marking. Unsound nets are where real processes lose orders, pay twice or wait forever.

## 5. BPMN pitfalls and their Petri-net form

- AND-split followed by an XOR-join: both branches run, the join fires twice → improper completion or duplicated work.
- XOR-split followed by an AND-join: only one branch runs, the join waits forever → deadlock.
- Loops without an exit condition, or with an exit that a guard can make unreachable → livelock.
- Cancellation that removes the token of one branch but not of its parallel siblings → leftover tokens.
- Event-based gateways where two events can arrive together → ambiguous outcome.

## 6. Soft-locks: a taxonomy

Consumed key or resource used on the wrong door; one-way transitions (a ledge you cannot climb back); missable items needed later; escort or companion death that blocks progress without a game over; timers that expire into a non-terminal state; save points after a point of no return; inventory limits that prevent picking up a required item; sequence breaks that skip a trigger. The checker reports the transition at which the goal stops being reachable (the point of no return), which is where the fix belongs.

## 7. Economies, exploits and strategy

List every source (where a resource enters), sink (where it leaves), converter and trader of each resource. Unbounded growth with no sink means inflation. An arbitrage loop exists when a cycle of exchanges multiplies value: with rates r₁…r_k around a cycle, Π rᵢ > 1; with weights −log rᵢ this is a negative cycle, found by Bellman–Ford. For strategy, check dominance (an option never better and sometimes worse than another is dominated and adds nothing), look for degenerate optimal play, and estimate balance by simulation where the game is too large for analysis (first-player win rate, win rate by faction).

## 8. Educational games

A learning game is valid when the winning path requires the target concept. Test it: list the actions that can lead to the goal and ask whether each requires applying the concept; look for brute-force paths (trying every option is cheap), guessing paths, and interface exploits. Check that feedback is specific to the mistake, that wrong answers are informative rather than merely punished, and that difficulty does not jump. These are properties too: "no path to the goal avoids using concept C" is checkable on the model when the concept-using actions are marked.

## 9. Severity and the finding template

| severity | meaning |
|---|---|
| critical | the goal or completion becomes impossible on a path a normal player or case can take |
| major | content or rules are unreachable or dead, invariants break, resources run away, cases end improperly |
| minor | ambiguity, inconsistency of wording, redundancy |
| info | observations without a defect |

Template: title; severity; the property violated; the shortest trace; the rule or transition responsible; why it happens (the guard or effect that causes it); the minimal fix; the result of re-checking the fixed model.
