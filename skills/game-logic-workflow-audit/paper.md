# Finding Soft-Locks and Unsound Workflows: Explicit-State Model Checking as an Explainable Reasoning Skill

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-07 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Games get stuck and processes lose cases for the same reason: some reachable situation was never imagined by the designer. A player who spends the only key on the wrong door, an order that is shipped twice because two parallel branches each trigger shipment, an approval that waits forever for a step that cannot happen — these are properties of a state space, and they can be found exhaustively rather than by luck. This report presents a reasoning skill that makes a language-model assistant extract a formal model from a rulebook, a level design or a workflow description, check it with a bundled explicit-state model checker, and report every finding with a shortest reproducing trace inside a semantic reasoning graph. For extended state machines the checker finds unreachable goals and content, deadlocks, soft-locks with their points of no return, transitions that can never fire, invariant violations, runaway resources and ambiguous rules; for Petri nets it checks the soundness of workflow nets. The skill adds the analysis of rules text, game economies, strategy and the pedagogical validity of educational games. In the worked example the checker finds two soft-locks in a small level, one of which was not designed into the example.

**Keywords:** model checking; game design; soft-lock; deadlock; Petri nets; workflow nets; soundness; explainable AI; large language models

---

## 1. Introduction

Playtesting finds the bugs that players happen to hit. Model checking finds every violation of a stated property in every reachable state of a model (Clarke et al., 1999; Baier & Katoen, 2008), and it returns a counterexample when a property fails. The technique has a long history in hardware and protocol verification (Holzmann, 1997) and in business-process analysis, where workflow nets and their soundness (van der Aalst, 1997, 1998) give a precise meaning to "the process always finishes properly". Its use in game design has been explored through logical representations of game rules (Smith et al., 2010), but it has remained a specialist's tool.

Language-model assistants change the economics of this. An assistant can read a rulebook or a level description, write down the model, run a checker and explain the result in the designer's terms. What it must not do is report a finding it cannot reproduce, or declare a design correct on the strength of intuition. The skill described here therefore couples the assistant to a small, dependency-free checker and records the audit as a semantic reasoning graph (Topal, 2026a), in which every finding is concluded from the model, the property and a concrete trace.

## 2. Models and properties

An **extended state machine** has control states, a finite set of variables with initial values, and transitions from one control state to another, each guarded by a conjunction of conditions on the variables and carrying a sequence of effects. A configuration is a control state together with a valuation of the variables. Goals are control states, optionally with a condition, and legitimate end states (a "game over" screen) are declared separately so that they are not mistaken for defects.

Let R be the set of configurations reachable from the initial one, G ⊆ R the goal configurations and C ⊆ R the configurations from which some goal is reachable. The central property of a level is that the goal stays reachable from every situation that is not a legitimate end, the branching-time property AG(¬end → EF goal). A configuration in R ∖ C that is not an end is soft-locked. A **point of no return** is a transition from a configuration in C to a non-end configuration outside C: it is the move after which the goal is lost, and it is where a fix belongs. The checker reports each point of no return once per transition, with a shortest trace to it, since breadth-first exploration reaches every configuration first along a shortest path. It also reports deadlocks (non-end configurations with no enabled transition), unreachable states, transitions never enabled in any reachable configuration, the first configuration violating each declared invariant, transitions that would push a variable outside its declared bounds (the signature of runaway resources and exploit loops, and a way of keeping the search finite), and events with several enabled transitions leading to different outcomes. Property requirements stated in prose are classified by the specification patterns of Dwyer et al. (1999) — absence, universality, existence, response, precedence — and their temporal-logic forms (Pnueli, 1977) are recorded in the skill's reference.

A **Petri net** has places, transitions with weighted input and output arcs, and markings (Murata, 1989). A workflow net is sound when, from one token in its source place, every reachable marking can still reach the marking with one token in its sink (option to complete), no other token remains when the sink is marked (proper completion), and every transition can fire in some reachable marking (no dead transitions) (van der Aalst, 1997). The checker tests all three, reports places whose token count exceeds a bound, and translates the classical modelling errors — an AND-split closed by an XOR-join, an XOR-split closed by an AND-join — into concrete traces.

The exploration is linear in the number of reachable configurations times the number of transitions, so the method is limited, as all explicit-state model checking is, by the size of the state space; the checker stops at a configurable bound and says so.

## 3. From checker output to a reasoning graph

The checker writes its result as a semantic reasoning graph. The model's fidelity to the rules or workflow it encodes is an assumption node, each property is a rule node, each trace is an evidence node, and each finding is a claim concluded by a step of exhaustive model checking whose warrant states that the trace is a concrete, shortest counterexample. When the search was truncated, the step is inductive and weaker, because absence of evidence in the explored part is not a proof. The model's untested fidelity to the implemented system is recorded as a gap.

This representation makes the epistemic situation explicit in a way that a list of bugs does not. Every finding is certain *relative to the model*, and the attribution of the overall verdict shows it: the fidelity assumption receives the largest share of the support, because every finding depends on it. A designer reading the graph sees immediately that the next question is not whether the checker is right but whether the model is.

## 4. Beyond reachability

Not every defect of a game or process is a reachability property. The skill reads rulebooks as text and looks for undefined or ambiguous terms (does "adjacent" include diagonals?), conflicting rules, unordered simultaneous effects and exceptions without scope. It analyses economies by their sources, sinks and converters, and detects infinite-money loops as cycles of exchanges whose rates multiply to more than one, a negative cycle under weights −log r that the Bellman–Ford algorithm finds (Bellman, 1958); the machinery of resource flows in game design (Adams & Dormans, 2012) gives the vocabulary. It checks strategy for dominated options and degenerate equilibria (Nash, 1950). For educational games it asks whether the winning path actually requires the concept the game is meant to teach, or whether guessing, brute force or the interface lets a player win without it — the question at the heart of the claim that games can be good learning environments (Gee, 2003), and itself a reachability property once the concept-using actions are marked in the model.

## 5. A worked example

A small level has a hall, an armory and a vault. The player can pick up one key in the hall, and each door consumes a key; the artifact in the vault is needed to leave through the exit.

**Figure 1.** The model as a state machine (from `examples/models/vault-level.json`).

<!-- BEGIN GENERATED: model-vault-level -->
```mermaid
stateDiagram-v2
    [*] --> start
    start --> hall : enter
    hall --> hall : pick_key [key_taken == false] / keys += 1, key_taken = true
    hall --> armory : open_armory [keys >= 1] / keys -= 1
    armory --> hall : leave_armory
    hall --> vault : open_vault [keys >= 1] / keys -= 1
    vault --> vault : take_artifact [artifact == false] / artifact = true
    vault --> hall : leave_vault
    hall --> exit : exit [artifact == true]
    exit --> [*]
```
<!-- END GENERATED: model-vault-level -->

The checker explores all nine reachable configurations and reports three findings.

<!-- BEGIN GENERATED: audit-vault-level -->
#### Model audit: Vault level

Explored 9 configurations over 5 of 5 declared states.
Observed variable ranges: keys ∈ [0, 1].

3 finding(s): 2 critical, 1 major.

##### 1. [critical] Point of no return: open_armory

After 'open_armory' (transition t3) in state hall the goal can never be reached again; the player can keep acting but never win. Variables at that point: artifact=false, key_taken=true, keys=0.

Shortest trace: `start —enter→ hall —pick_key→ hall —open_armory→ armory`

Property: From every reachable situation the goal must remain reachable unless the situation is a legitimate end (no soft-lock). Fix: Keep the goal reachable after this move: add an alternative route or resource, make the move reversible, or forbid it while it would strand the player.

##### 2. [critical] Point of no return: leave_vault

After 'leave_vault' (transition t7) in state vault the goal can never be reached again; the player is stuck. Variables at that point: artifact=false, key_taken=true, keys=0.

Shortest trace: `start —enter→ hall —pick_key→ hall —open_vault→ vault —leave_vault→ hall`

Property: From every reachable situation the goal must remain reachable unless the situation is a legitimate end (no soft-lock). Fix: Keep the goal reachable after this move: add an alternative route or resource, make the move reversible, or forbid it while it would strand the player.

##### 3. [major] Deadlock in state hall

No action is possible in hall with artifact=false, key_taken=true, keys=0, and it is not a legitimate end state.

Shortest trace: `start —enter→ hall —pick_key→ hall —open_armory→ armory —leave_armory→ hall`

Property: Every situation that is not a legitimate end must allow at least one action (no deadlock). Fix: Give this situation an exit, or declare it a legitimate end state if that is intended.
<!-- END GENERATED: audit-vault-level -->

The first point of no return is the intended defect of the example: opening the armory spends the only key, after which the vault can never be opened. The second was not designed into the example and was found by the search: leaving the vault without taking the artifact strands the player in the same way, because the vault door has consumed the key. Both lead to a dead hall, the deadlock reported third. Each fix suggested by the analysis — doors that keep the key, or a guard that prevents leaving the vault empty-handed — removes all findings, and the repaired model is part of the test suite. A companion Petri-net model of an order process in the repository shows the workflow side: payment and packing run in parallel after an AND-split, but shipment is modelled as an XOR-join, so the end place is marked while a token remains and the correct final marking is never reached; replacing the XOR-join by an AND-join makes the net sound.

**Figure 2.** The audit as a semantic reasoning graph, written by the checker.

<!-- BEGIN GENERATED: mermaid-game-logic-workflow-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Does Vault level satisfy the<br/>audited properties?"}
    A1>"<b>A1</b> The model faithfully encodes the<br/>rules or workflow as written"]
    G1("<b>G1</b> ? Fidelity of the model to the<br/>implemented game or system is<br/>untested")
    R1[["<b>R1</b> Every situation that is not a<br/>legitimate end must allow at least<br/>one action (no deadlock)"]]
    R2[["<b>R2</b> From every reachable situation the<br/>goal must remain reachable unless<br/>the situation is a legitimate end<br/>(no soft-lock)"]]
    E1[/"<b>E1</b> Trace: start —enter→ hall<br/>—pick_key→ hall —open_armory→<br/>armory<br/><i>p 1.00</i>"/]
    I1(("MC · v 1.00"))
    F1("<b>F1</b> Point of no return: open_armory<br/>[critical]<br/><i>v 1.00</i>")
    T1[\"<b>T1</b> Keep the goal reachable after this<br/>move: add an alternative route or<br/>resource, make the move<br/>reversible, or forbid it while it …"/]
    E2[/"<b>E2</b> Trace: start —enter→ hall<br/>—pick_key→ hall —open_vault→ vault<br/>—leave_vault→ hall<br/><i>p 1.00</i>"/]
    I2(("MC · v 1.00"))
    F2("<b>F2</b> Point of no return: leave_vault<br/>[critical]<br/><i>v 1.00</i>")
    T2[\"<b>T2</b> Keep the goal reachable after this<br/>move: add an alternative route or<br/>resource, make the move<br/>reversible, or forbid it while it …"/]
    E3[/"<b>E3</b> Trace: start —enter→ hall<br/>—pick_key→ hall —open_armory→<br/>armory —leave_armory→ hall<br/><i>p 1.00</i>"/]
    I3(("MC · v 1.00"))
    F3("<b>F3</b> Deadlock in state hall [major]<br/><i>v 1.00</i>")
    T3[\"<b>T3</b> Give this situation an exit, or<br/>declare it a legitimate end state<br/>if that is intended."/]
    C1(["<b>C1</b> Vault level violates the audited<br/>properties: 3 finding(s), 2<br/>critical<br/><i>v 1.00</i>"])
    G1 -->|threatens| A1
    A1 --> I1
    R2 --> I1
    E1 --> I1
    I1 ==> F1
    F1 -->|supports| C1
    T1 -->|fixes| F1
    A1 --> I2
    R2 --> I2
    E2 --> I2
    I2 ==> F2
    F2 -->|supports| C1
    T2 -->|fixes| F2
    A1 --> I3
    R1 --> I3
    E3 --> I3
    I3 ==> F3
    F3 -->|supports| C1
    T3 -->|fixes| F3
    C1 -.->|answers| Q1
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
    class A1 assumption
    class G1 gap
    class R1,R2 rule
    class E1,E2,E3 evidence
    class I1,I2,I3 inference
    class F1,F2,F3 claim
    class T1,T2,T3 action
    class C1 conclusion
```
<!-- END GENERATED: mermaid-game-logic-workflow-audit -->

## 6. Limitations

A model check proves properties of the model, not of the code or the printed rules from which the model was extracted, and an assistant can extract a wrong model. The skill makes this the first assumption of every audit and asks for the modelling choices to be recorded, but it cannot remove the risk. Explicit-state exploration is limited by state-space size; abstraction and bounds keep it tractable at the cost of completeness, which the graph records. The checker handles reachability, invariants and soundness, not arbitrary temporal-logic formulas, for which established model checkers remain the right tool. The practical value of assistant-driven model checking for designers is untested; comparing its findings with the defects reported in playtesting and after release would be a natural evaluation.

## 7. Conclusion

Soft-locks and unsound workflows are found most reliably by looking at every reachable situation, and an assistant equipped with a small checker can do that from a description in prose. Recording the audit as a reasoning graph keeps each finding tied to the trace that reproduces it and keeps the one thing the checker cannot vouch for, the fidelity of the model, in plain view.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/game-logic-workflow-audit` (`scripts/model_audit.py`); models in `examples/models/`; worked example in `examples/game-logic-workflow-audit.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Adams, E., & Dormans, J. (2012). *Game Mechanics: Advanced Game Design*. New Riders.

Baier, C., & Katoen, J.-P. (2008). *Principles of Model Checking*. MIT Press.

Bellman, R. (1958). On a routing problem. *Quarterly of Applied Mathematics, 16*(1), 87–90.

Clarke, E. M., Grumberg, O., & Peled, D. A. (1999). *Model Checking*. MIT Press.

Dwyer, M. B., Avrunin, G. S., & Corbett, J. C. (1999). Patterns in property specifications for finite-state verification. In *Proceedings of the 21st International Conference on Software Engineering (ICSE 1999)* (pp. 411–420).

Gee, J. P. (2003). *What Video Games Have to Teach Us About Learning and Literacy*. Palgrave Macmillan.

Holzmann, G. J. (1997). The model checker SPIN. *IEEE Transactions on Software Engineering, 23*(5), 279–295.

Murata, T. (1989). Petri nets: Properties, analysis and applications. *Proceedings of the IEEE, 77*(4), 541–580.

Nash, J. F. (1950). Equilibrium points in n-person games. *Proceedings of the National Academy of Sciences, 36*(1), 48–49.

Pnueli, A. (1977). The temporal logic of programs. In *18th Annual Symposium on Foundations of Computer Science (FOCS 1977)* (pp. 46–57).

Smith, A. M., Nelson, M. J., & Mateas, M. (2010). LUDOCORE: A logical game engine for modeling videogames. In *Proceedings of the 2010 IEEE Conference on Computational Intelligence and Games* (pp. 91–98).

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

van der Aalst, W. M. P. (1997). Verification of workflow nets. In *Application and Theory of Petri Nets 1997*, LNCS 1248 (pp. 407–426). Springer.

van der Aalst, W. M. P. (1998). The application of Petri nets to workflow management. *Journal of Circuits, Systems, and Computers, 8*(1), 21–66.

## How to cite

```bibtex
@techreport{topal2026games,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Finding Soft-Locks and Unsound Workflows: Explicit-State Model Checking as an Explainable Reasoning Skill},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-07},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
