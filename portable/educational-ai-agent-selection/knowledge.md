# Knowledge file for educational-ai-agent-selection
Reference material for the educational-ai-agent-selection instructions, from https://github.com/selcuktopalidu/semantic-reasoning-skills. Each section below is one file of the skill.

---

# File: references/causal-reasoning.md

# Causal reasoning toolkit

Questions with *why*, *what if*, *would it have happened anyway*, *what will happen if we change X*, or *who caused the damage* are causal. Association alone answers none of them. Draw the causal assumptions explicitly, because every causal conclusion rests on some.

## Contents
1. Three rungs
2. The three junctions
3. Adjustment: backdoor and front-door
4. Threats to a causal claim
5. Designs that earn causal conclusions
6. Judging causation from observational evidence
7. Causation in law and blame
8. Root-cause analysis
9. Encoding in the graph

## 1. Three rungs (Pearl)

| rung | question | quantity |
|---|---|---|
| association | what do we see together? | P(y \| x) |
| intervention | what happens if we make X = x? | P(y \| do(x)) |
| counterfactual | given what happened, what would have happened had X been different? | P(y_x \| x′, y′) |

Data from a lower rung cannot answer a higher-rung question without causal assumptions. State them.

## 2. The three junctions

- **Chain** X → M → Y. M is a *mediator*. Conditioning on M blocks the path; adjusting for M removes part of X's effect, so do not adjust for mediators when estimating a total effect.
- **Fork** X ← Z → Y. Z is a *confounder* (common cause). X and Y are associated even if X does nothing to Y. Conditioning on Z blocks the spurious path.
- **Collider** X → C ← Y. X and Y are independent until you condition (or select) on C or a descendant of C, which *opens* a spurious path (Berkson's paradox: hospital patients, published studies, successful start-ups).

A path is blocked by a set Z if it contains a chain or fork whose middle node is in Z, or a collider that is not in Z and has no descendant in Z. If every path between X and Y is blocked, X and Y are d-separated given Z.

## 3. Adjustment

**Backdoor criterion.** A set Z identifies the effect of X on Y if no member of Z is a descendant of X and Z blocks every path from X to Y that starts with an arrow into X. Then P(y | do(x)) = Σ_z P(y | x, z) P(z).

**Front-door criterion.** If the confounder is unobserved but X affects Y only through a mediator M, M has no unblocked backdoor path from X, and every backdoor path from M to Y is blocked by X, then P(y | do(x)) = Σ_m P(m | x) Σ_x′ P(y | m, x′) P(x′).

If no adjustment set exists among measured variables, the effect is not identified from these data; say so, and say which measurement would fix it.

## 4. Threats to a causal claim

Confounding; reverse causation (the outcome drives the exposure); selection bias (conditioning on a collider, survivorship, loss to follow-up); measurement error; regression to the mean; Simpson's paradox (the aggregate and the stratified associations point in opposite directions — which one is causal depends on the graph, not on the numbers); spurious correlation between trending time series; Granger "causality", which is predictive precedence, not causation.

## 5. Designs that earn causal conclusions

Randomised controlled trials (randomisation breaks every arrow into X). Natural experiments. Difference-in-differences (needs parallel pre-trends). Instrumental variables (the instrument moves X, has no other route to Y, and shares no cause with Y). Regression discontinuity (units just either side of a threshold are comparable). Matching or weighting on measured confounders (only as good as the confounder list). Synthetic control for single treated units.

Effect measures: risk difference, risk ratio, odds ratio, hazard ratio, number needed to treat NNT = 1 / absolute risk reduction. Always give absolute effects next to relative ones.

## 6. Judging causation from observational evidence

The Bradford Hill considerations (1965): strength, consistency, specificity, temporality, biological gradient (dose–response), plausibility, coherence, experiment, analogy. Only temporality (cause before effect) is necessary; the rest raise or lower confidence and are not a checklist to tick. Combine them with an explicit graph of the confounders you can and cannot rule out.

## 7. Causation in law and blame

- **But-for test**: would the harm have occurred without the act? Fails under overdetermination (two independent fires, each sufficient) and preemption.
- **NESS** (Wright, after Hart and Honoré): a condition is a cause if it is a Necessary Element of a Sufficient Set of actual conditions. It handles overdetermination.
- **INUS** (Mackie): an Insufficient but Non-redundant part of an Unnecessary but Sufficient condition.
- **Legal causation** filters factual causes: foreseeability or proximate cause (common law), adequate causation (many civil-law systems), and the protective purpose of the violated rule. Intervening free, deliberate acts can break the chain.
- Contributory causes may lead to apportionment; keep "caused" (factual) and "responsible" (normative) in separate nodes.

## 8. Root-cause analysis

Separate the event, the immediate causes, the contributing conditions and the systemic causes. "Five whys" is quick but linear and tends to stop at a person; prefer a tree. A fault tree is Boolean: the top event is an OR or AND of sub-events; its minimal cut sets are the smallest combinations of basic events that produce it. Test each candidate root cause counterfactually: had it not been present, would the event have been prevented? A cause that passes and is under someone's control is a fix target.

## 9. Encoding in the graph

- Assumed causal structure: `causes` edges (`sign` "+" or "-", optional `weight`). Observed association: `correlates`. Never use `causes` for something only observed together.
- Causal conclusions are steps with method `causal.intervention`, `causal.counterfactual` or `causal.mechanism`; their strength reflects the design (an RCT step is stronger than an adjusted observational one).
- Unmeasured confounders are `gap` nodes linked to the step they threaten.
- The checker reports common causes (possible confounders), mediators, colliders and feedback loops among `causes` edges; address each one in the answer.

---

# File: references/educational-ai-agents.md

# Selecting educational AI agents

Shared management methods (evidence, measures and gaming, causal evaluation, experiments, decision analysis, people and data) are in `references/management-methods.md`; fuzzy grading and fuzzy TOPSIS are in `references/fuzzy-logic.md`.

## Contents
1. What is being selected, and for whom
2. What counts as educational value
3. Evidence about AI tutors
4. Gates: requirements an agent must meet before it is ranked
5. Criteria for ranking
6. Testing an agent before buying it
7. Running a pilot
8. Governance after adoption
9. Graph pattern and checklist

## 1. What is being selected, and for whom

Educational AI agents include tutors that explain and give feedback, assistants for teachers (planning, marking, feedback), recommenders that choose the next activity or game, graders and proctoring tools, and chatbots for information. Fix the learners (age, level, language, special needs), the subject and curriculum, the setting (classroom, homework, self-study), who controls the agent (teacher, learner, institution) and the decision it supports.

## 2. What counts as educational value

Educational value is learning that the learner can show without the agent and that lasts: performance on an unassisted test after use, retention after a delay, and transfer to new problems. Engagement, time on task, satisfaction and performance while the agent is helping are not learning and can move in the opposite direction. Write this definition into the graph before comparing agents, because vendors usually report the other measures.

## 3. Evidence about AI tutors

- Human one-to-one tutoring has long been the benchmark for effective instruction (Bloom 1984). Earlier intelligent tutoring systems came close to human tutors in a review of controlled studies (VanLehn 2011), and a meta-analysis found substantial average gains from intelligent tutoring (Kulik & Fletcher 2016).
- Design decides whether a generative AI tutor helps or harms. In a randomised trial with nearly a thousand high-school mathematics students in Turkey, an unrestricted GPT-4 assistant raised scores during assisted practice but students who had used it did worse once access was removed; a version with teacher-designed safeguards raised practice scores further and largely avoided that harm (Bastani et al. 2025).
- A tutor built on pedagogical best practices (brief responses, students attempting first, solutions supplied to the tutor to avoid errors) produced larger learning gains in less time than an active-learning class in a randomised trial in a university physics course (Kestin et al. 2025).
- Treat published effects as evidence about a design in a setting. Ask whether the candidate shares the design features that produced the effect, and whether the setting (age, subject, language, access) is similar.

## 4. Gates: requirements an agent must meet before it is ranked

Gates are pass-or-fail conditions; an agent that fails one is not ranked, whatever its scores, until it passes.

- **Data protection.** A lawful basis for processing learners' data and for any transfer abroad, a data-processing agreement, data minimisation, retention limits, no use of learners' data to train the vendor's models without a basis (GDPR, with its special protection for children; Turkey's KVKK; in the United States FERPA and COPPA).
- **Child safety.** Age-appropriate content filtering, no manipulative design, a route to report harmful output, no unsupervised open-ended chat for young children unless designed for it.
- **Prohibited and high-risk uses.** Under the EU AI Act, emotion recognition in education is prohibited except for medical or safety reasons, and systems that decide access or admission, evaluate learning outcomes (including when the result steers the learning process), assess the appropriate level of education or monitor students during tests are high-risk, with obligations for providers and deployers.
- **Accessibility and language.** Usable by the learners who must use it, in their language, with assistive technologies.
- **Institutional rules.** Procurement law, the ministry's or university's rules on digital tools, and any ethics approval needed for research use.

## 5. Criteria for ranking

Weight these for the decision at hand and grade each candidate with stated scales:

1. **Learning evidence**: unassisted, retained learning in comparable settings; quality of the studies (randomised, independent, pre-registered).
2. **Pedagogical design**: does it make learners attempt first, scaffold rather than hand over answers, give feedback on errors, adapt difficulty, and align with the curriculum?
3. **Accuracy**: measured error rate on a test set of curriculum items in the learners' language, with errors classified by severity.
4. **Teacher agency**: dashboards, control over what the agent does, visibility of learners' interactions, override.
5. **Equity and accessibility**: performance across groups, languages and devices; cost to families.
6. **Integration and cost**: fit with existing platforms, total cost per learner per year, vendor lock-in and exit.
7. **Learner acceptance**: wanted, but with a low weight, since it is not learning.

Rank with weighted criteria or fuzzy TOPSIS and report how far the weights must move to change the winner.

## 6. Testing an agent before buying it

- Build a test set of curriculum items (for example 100–200, covering topics and difficulty) with model answers; run each agent and count errors, classifying them as harmless, misleading or harmful.
- Red-team for safety: requests for answers to graded work, off-topic and harmful requests, attempts to extract personal data, prompts in the learners' dialects.
- Check behaviour on student-like attempts: does it give the answer away, or ask for an attempt and give hints?
- Record versions and dates; agents change silently.

## 7. Running a pilot

Randomise at class or school level where possible, or use a comparison group; pre-register the primary outcome (an unassisted test), a delayed retention test, and counter-measures (teacher workload, error reports, equity gaps). Keep the agent's configuration fixed during the pilot. Obtain ethics approval and informed consent where research is involved, and give learners in the comparison group access afterwards if the agent proves useful.

## 8. Governance after adoption

An owner for the agent; a log of versions and configuration; periodic accuracy and safety checks; a channel for teachers and learners to report problems; review of learning outcomes each term; an exit plan with data deletion.

## 9. Graph pattern and checklist

The selection question is the `question`; the definition of educational value is a `definition` node; gates are `rule` nodes applied by subsumption steps; candidate agents are `hypothesis` nodes in one group or `claim` nodes; their design features and measured results are `fact` or `evidence` nodes; published studies support claims by `defeasible.analogy` steps whose strength reflects the similarity of design and setting; the ranking is a computation with weights in `formal`; vendor claims and enthusiasm are objections answered by the definition of value; the pilot is an `action`; unknown effects in the local setting are `gap` nodes.

Checklist: learners, subject, setting and decision; the definition of value; evidence for each candidate's design; gates (data protection, child safety, prohibited and high-risk uses, accessibility, institutional rules); criteria and weights; accuracy test set and red-team results; ranking and sensitivity; pilot design; governance and exit.

## References

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), e2422633122. · Bloom, B. S. (1984). The 2 sigma problem: The search for methods of group instruction as effective as one-to-one tutoring. *Educational Researcher, 13*(6), 4–16. · Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning: An RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports, 15*, 17458. · Kulik, J. A., & Fletcher, J. D. (2016). Effectiveness of intelligent tutoring systems: A meta-analytic review. *Review of Educational Research, 86*(1), 42–78. · Regulation (EU) 2024/1689 (Artificial Intelligence Act), Art. 5(1)(f) and Annex III, point 3. · VanLehn, K. (2011). The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems. *Educational Psychologist, 46*(4), 197–221.

---

# File: references/formal-logic.md

# Formal logic toolkit

Formalising is worth the effort when it shows something prose hides: a missing premise, a quantifier that does the real work, an inference that only looks valid. Formalise the load-bearing claims, not every sentence.

## Contents
1. From sentences to formulas
2. Valid forms and their look-alikes
3. Categorical syllogisms
4. Quantifiers and scope
5. Modal and deontic logic
6. Defeasible reasoning and argumentation
7. Temporal and program logics
8. Informal fallacies
9. Inconsistency and revision

## 1. From sentences to formulas

1. Fix the domain of discourse and the vocabulary: constants for individuals, predicates for properties and relations.
2. Split compound sentences into atomic propositions; give each a letter or predicate.
3. Map connectives with care. "A unless B" is ¬B → A. "A only if B" is A → B. "A if B" is B → A. "Neither A nor B" is ¬A ∧ ¬B. "A but B" is A ∧ B (the contrast is pragmatic, not logical).
4. Make quantifiers explicit: "Contracts must be signed" is ∀x (Contract(x) → MustSigned(x)), and the generic may actually admit exceptions (see §6).
5. State the formal argument as premises ⊢ conclusion, then check it: by truth table for small propositional cases, by natural deduction, or by searching for a counter-model (an interpretation making every premise true and the conclusion false). One counter-model refutes validity.

Validity is about form; soundness adds true premises. A valid argument from a doubtful premise is as doubtful as that premise.

## 2. Valid forms and their look-alikes

| valid | form | invalid look-alike | form |
|---|---|---|---|
| modus ponens | A → B, A ⊢ B | affirming the consequent | A → B, B ⊬ A |
| modus tollens | A → B, ¬B ⊢ ¬A | denying the antecedent | A → B, ¬A ⊬ ¬B |
| hypothetical syllogism | A → B, B → C ⊢ A → C | converse error | A → B ⊬ B → A |
| disjunctive syllogism | A ∨ B, ¬A ⊢ B | affirming a disjunct | A ∨ B, A ⊬ ¬B (unless exclusive) |
| constructive dilemma | A → C, B → C, A ∨ B ⊢ C | false dilemma | assumes A ∨ B without warrant |
| contraposition | A → B ⊢ ¬B → ¬A | | |
| reductio | Γ, A ⊢ ⊥ gives Γ ⊢ ¬A | | |
| De Morgan | ¬(A ∧ B) ⊣⊢ ¬A ∨ ¬B | | |

## 3. Categorical syllogisms

Standard forms: **A** "All S are P", **E** "No S is P", **I** "Some S is P", **O** "Some S is not P". A is universal affirmative, E universal negative, I particular affirmative, O particular negative. A distributes the subject, E both terms, I neither, O the predicate.

Rules for validity (traditional): the middle term is distributed at least once; a term distributed in the conclusion is distributed in its premise; not both premises negative; a negative premise requires a negative conclusion and vice versa; under the modern (Boolean) reading, two universal premises cannot give a particular conclusion.

Under the Boolean interpretation 15 moods are valid; with existential import (traditional square of opposition) 24 are. Classic first-figure moods: Barbara (AAA), Celarent (EAE), Darii (AII), Ferio (EIO). Check existential import explicitly when a premise may be about an empty class ("All unicorns…").

Typical failures: undistributed middle ("All cats are mammals; all dogs are mammals; so all cats are dogs"), illicit major or minor, existential fallacy.

Natural-logic style monotonicity is a fast check on everyday inferences: "All dogs bark" licenses replacing "dogs" by a narrower term (puppies) but not by a broader one (animals); "Some dogs bark" licenses broadening. Negation reverses the direction.

## 4. Quantifiers and scope

∀x∃y R(x, y) ("everyone has someone they trust") does not entail ∃y∀x R(x, y) ("someone is trusted by everyone"); the reverse direction does hold. Most ambiguities in legal, medical and policy texts are scope ambiguities: "Every patient must see a doctor", "All employees may not use the account", "not all" versus "all … not". List the readings, formalise each, and decide which the context supports; when nothing decides, say so.

Generalised quantifiers ("most", "few", "almost all") are better treated as fuzzy quantifiers (see fuzzy-logic.md) than forced into ∀ or ∃.

## 5. Modal and deontic logic

Alethic: □A (necessarily), ◇A (possibly), ◇A ≡ ¬□¬A.

Deontic (standard system SDL): O A (obligatory), P A (permitted), F A (forbidden). P A ≡ ¬O ¬A and F A ≡ O ¬A. SDL validates O A → P A ("ought implies may").

Known traps. Ross's paradox: O(post the letter) ⊢ O(post it or burn it) in SDL, so read derived disjunctive obligations with care. Contrary-to-duty obligations (Chisholm): "you ought not to cause damage; if you do, you ought to compensate" needs a conditional obligation O(B | A), not O(A → B) or A → O B. Model such norms as defeasible rules with conditions (§6) rather than in bare SDL.

Distinguish the deontic status (obligatory, forbidden…), the legal or validity consequence (void, voidable, valid), and the factual question (did it happen?). They live in different nodes.

## 6. Defeasible reasoning and argumentation

Most real rules have exceptions: "if A then normally B". A defeasible rule licenses B from A unless an exception is shown. In the graph: apply the rule in a step with method `defeasible.default`; each exception is an objection that undercuts the step.

Priority principles for conflicting rules: specificity (the more specific rule wins), recency, source hierarchy. In law these are lex specialis, lex posterior and lex superior (see the legal skill).

Abstract argumentation (Dung): arguments and an attack relation. A set is conflict-free if no member attacks another; an argument is acceptable w.r.t. a set if the set attacks all its attackers. The grounded extension is the least fixed point: accept everything unattacked, reject what accepted arguments attack, repeat. It is sceptical (accepts only what survives every reading). Preferred extensions are maximal admissible sets and can show several coherent positions.

Structured argumentation (ASPIC+) separates three attacks: rebut (attack the conclusion), undermine (attack a premise), undercut (attack the inference). Attack only succeeds as a defeat if the attacker is not weaker by the preference ordering.

The Toulmin layout maps onto the graph: data = facts/evidence, warrant = rule, backing = source of the rule, qualifier = strength and values, rebuttal = objections, claim = conclusion.

Argumentation schemes (Walton) with their critical questions are a good source of objections: argument from expert opinion (is the source an expert in this field? is the claim consistent with other experts? is the expert biased?), from analogy (are the cases similar in the respects that matter? are there relevant differences?), from cause to effect (how strong is the link? could something else intervene?), from consequences (how likely are they? are there side effects?).

## 7. Temporal and program logics

Linear temporal logic: G p (always), F p (eventually), X p (next), p U q (p until q). Safety properties have the form G ¬bad ("nothing bad ever happens"); liveness properties have the form G (request → F response). A counterexample to safety is a finite trace; to liveness, an infinite one (a loop).

Hoare logic: {P} C {Q} — if P holds before C and C terminates, Q holds after. Loops need an invariant (true before, preserved by each iteration, and with the exit condition implying the postcondition) and, for termination, a variant that decreases in a well-founded order.

## 8. Informal fallacies

Relevance: ad hominem, straw man, appeal to illegitimate authority, appeal to popularity, red herring, tu quoque. Presumption: begging the question (the conclusion hides in a premise; the checker reports it as circular support), false dilemma, loaded question, hasty generalisation, slippery slope without causal support. Ambiguity: equivocation (a term shifts meaning between premises — fix one definition node per term), amphiboly, composition and division. Probability: base-rate neglect, conjunction fallacy (P(A ∧ B) ≤ P(A)), gambler's fallacy, prosecutor's fallacy (confusing P(evidence | innocent) with P(innocent | evidence)). Causation: post hoc, cum hoc, reverse causation, ignoring a common cause. Selection: cherry-picking, survivorship bias, Texas sharpshooter.

A fallacy label is not a refutation. Say which premise or step fails and why, and put it in the graph as an attack or undercut.

## 9. Inconsistency and revision

If the premises entail a contradiction, find a minimal inconsistent subset (removing any one member restores consistency); one of its members must go. Prefer to give up what is least entrenched: an assumption before a fact, a weak source before a strong one, a general rule before a specific one. Revise minimally (AGM spirit) and record what was given up as a `rejected` node with the reason.

---

# File: references/fuzzy-logic.md

# Fuzzy logic toolkit

Use fuzzy degrees for **vagueness**: predicates with borderline cases ("reasonable time", "high risk", "material breach", "mild fever", "most sources"). Use probability for **uncertainty** about crisp facts. A fact can be perfectly known and still only partly satisfy a vague predicate; a crisp fact can be unknown. "Unknown" is not "borderline": a missing fact is a `gap`, not μ = 0.5.

## Contents
1. Membership functions
2. Linguistic variables and hedges
3. Connectives: t-norms, t-conorms, negation
4. Implications
5. Fuzzy rule bases and defuzzification
6. Aggregation and fuzzy quantifiers
7. Fuzzy numbers and fuzzy multi-criteria decisions
8. Beyond [0, 1]: intuitionistic, picture, neutrosophic and related sets
9. Choosing numbers honestly

## 1. Membership functions

A fuzzy set A on a universe X is a function μ_A : X → [0, 1].

- Triangular (a, b, c): 0 for x ≤ a; (x − a)/(b − a) on [a, b]; (c − x)/(c − b) on [b, c]; 0 for x ≥ c.
- Trapezoidal (a, b, c, d): rises on [a, b], equals 1 on [b, c], falls on [c, d].
- Shoulder (open-ended) forms for "at least" concepts: 0 up to a, linear to 1 at b, then 1.
- Gaussian exp(−(x − m)² / 2σ²) and sigmoid 1 / (1 + e^(−k(x − m))) when a smooth curve is defensible.

Anchor the break points on something outside the case: a statute, a guideline, a market convention, a clinical threshold, an explicit design spec. Put the function in a `definition` node so the reader can disagree with it.

Example: "the delivery was late" on days past the agreed date: μ = 0 up to 2 days, linear to 1 at 10 days. A delay of 6 days gives μ = (6 − 2)/(10 − 2) = 0.5.

## 2. Linguistic variables and hedges

A linguistic variable (Zadeh) has a name (risk), a term set (low, medium, high), a universe (0–100 score) and a membership function per term. Classic hedges: *very* A = μ², *more or less* A = √μ, *not* A = 1 − μ. Hedges change the shape of a set; they do not add information.

## 3. Connectives

| | t-norm T (AND) | t-conorm S (OR) |
|---|---|---|
| Gödel / Zadeh | min(a, b) | max(a, b) |
| product / probabilistic | a·b | a + b − a·b |
| Łukasiewicz | max(0, a + b − 1) | min(1, a + b) |
| drastic | min(a, b) if max(a, b) = 1, else 0 | max(a, b) if min(a, b) = 0, else 1 |

Ordering: drastic ≤ Łukasiewicz ≤ product ≤ min for every pair of arguments. Each pair above is dual under N(x) = 1 − x: S(a, b) = 1 − T(1 − a, 1 − b). Only min is idempotent (T(a, a) = a), which is why it suits conditions that restate the same requirement; product suits independent requirements; Łukasiewicz punishes accumulated shortfalls.

The graph checker uses min/max by default, which reads as the weakest-link principle for chains and "the best single argument decides" for alternatives. Run it again with `--tnorm product` or `--tconorm probsum` to see whether the conclusion depends on that choice; if it does, say so.

## 4. Implications

| name | I(a, b) | family |
|---|---|---|
| Gödel | 1 if a ≤ b, else b | residuum of min |
| Goguen | 1 if a ≤ b, else b / a | residuum of product |
| Łukasiewicz | min(1, 1 − a + b) | residuum of Łukasiewicz |
| Kleene–Dienes | max(1 − a, b) | S-implication |
| Reichenbach | 1 − a + a·b | S-implication |

Residuated implications satisfy the generalised modus ponens T(a, I(a, b)) ≤ b. The "Mamdani implication" min(a, b) used in fuzzy control is a conjunction, not an implication; it is fine inside a rule base, wrong as a logical conditional.

## 5. Fuzzy rule bases

Mamdani: fuzzify inputs → evaluate each rule's antecedent (AND = T, OR = S) → clip or scale the consequent set by that degree → aggregate all rules with max → defuzzify, usually by centroid x* = ∫ x μ(x) dx / ∫ μ(x) dx (or mean of maxima). Sugeno/TSK: consequents are functions of the inputs; the output is the firing-strength-weighted average. In the graph a fuzzy rule base is one step with method `fuzzy.rule`, its rules as `rule` nodes and the fuzzified inputs as premises.

## 6. Aggregation and fuzzy quantifiers

Weighted mean Σ wᵢaᵢ with Σ wᵢ = 1. OWA (Yager): sort the arguments in decreasing order, then apply weights by position; weights (1, 0, …, 0) give max, (0, …, 0, 1) give min, uniform weights give the mean. Orness = Σᵢ wᵢ (n − i)/(n − 1) measures how "or-like" the operator is.

Fuzzy quantifiers (Zadeh): "most A are B" is true to the degree μ_most(r), with r = Σ min(μ_A(x), μ_B(x)) / Σ μ_A(x) (sigma-count proportion). An illustrative "most": 0 for r ≤ 0.3, (r − 0.3)/0.5 for 0.3 < r < 0.8, 1 for r ≥ 0.8. State the quantifier's definition whenever the conclusion turns on it.

## 7. Fuzzy numbers and fuzzy multi-criteria decisions

A triangular fuzzy number (l, m, u) models an estimate "about m, between l and u". Addition is component-wise; multiplication by a positive scalar scales each component; products of two fuzzy numbers are approximated component-wise. The vertex distance between ã and b̃ is d = √((1/3)[(l₁ − l₂)² + (m₁ − m₂)² + (u₁ − u₂)²]).

Fuzzy TOPSIS (Chen, 2000) for ranking alternatives under criteria: build the fuzzy decision matrix x̃ᵢⱼ = (lᵢⱼ, mᵢⱼ, uᵢⱼ) from linguistic ratings; normalise each criterion j — for a benefit criterion with u*ⱼ = maxᵢ uᵢⱼ use (lᵢⱼ/u*ⱼ, mᵢⱼ/u*ⱼ, uᵢⱼ/u*ⱼ), for a cost criterion with l⁻ⱼ = minᵢ lᵢⱼ use (l⁻ⱼ/uᵢⱼ, l⁻ⱼ/mᵢⱼ, l⁻ⱼ/lᵢⱼ); multiply by the fuzzy weights; take the fuzzy positive ideal (1, 1, 1) and negative ideal (0, 0, 0); sum the vertex distances to obtain d⁺ᵢ and d⁻ᵢ; rank by closeness CCᵢ = d⁻ᵢ / (d⁺ᵢ + d⁻ᵢ). Report how the ranking moves when the weights change. Always compute in code.

## 8. Beyond [0, 1]

| model | grades | constraint | use when |
|---|---|---|---|
| intuitionistic fuzzy (Atanassov, 1986) | membership μ, non-membership ν | μ + ν ≤ 1; hesitancy π = 1 − μ − ν | support and opposition are assessed separately and may leave a gap |
| Pythagorean fuzzy (Yager, 2013) | μ, ν | μ² + ν² ≤ 1 | as above, with a larger admissible region |
| picture fuzzy (Cuong, 2014) | positive μ, neutral η, negative ν | μ + η + ν ≤ 1; refusal ρ = 1 − (μ + η + ν) | expert panels and votes where abstention and neutrality carry meaning |
| spherical fuzzy (Kutlu Gündoğdu & Kahraman, 2019) | μ, η, ν | μ² + η² + ν² ≤ 1 | three-way judgements with a wider range |
| neutrosophic (Smarandache) | truth T, indeterminacy I, falsity F | each in [0, 1], 0 ≤ T + I + F ≤ 3 | indeterminacy is independent of truth and falsity |
| soft sets (Molodtsov, 1999), rough sets (Pawlak, 1982) | parameterised families; lower/upper approximations | — | parameter-based descriptions; granularity of the available attributes |

The SRG stores one `truth` value per node. When a richer grade matters, keep it in `formal` or `tags` (for example `"formal": "IFS(μ=0.6, ν=0.2)"`), reason with it explicitly, and pass a defensible scalar to `truth` (for an intuitionistic value, μ is the cautious choice and μ + π the optimistic one; report both if they lead to different answers).

## 9. Choosing numbers honestly

- Derive μ from a stated membership function whenever possible; otherwise use the coarse scale in graph-spec.md and say that it is a judgement.
- Two decimals are already more precision than most judgements deserve.
- Run a sensitivity check: move the uncertain degrees by ±0.1 or ±0.2 (`rgraph.py explain` lists what each conclusion depends on). If the answer flips inside that band, the answer is "it depends on X", and X is what the user needs to know.
- Do not turn probability into fuzziness or back. "Probably late" is a confidence; "somewhat late" is a truth degree.

---

# File: references/graph-spec.md

# Semantic Reasoning Graph (SRG) 1.0

An SRG is the argument behind an answer, drawn as a typed graph. Every node is one proposition (or one reasoning step, or one thing in the world), every edge says how two of them are related, and numbers on nodes say how strongly each proposition holds. The graph is built *while* reasoning, not afterwards: if the graph does not support the answer, the answer changes.

Read this file before drawing the first graph in a conversation. `scripts/rgraph.py` implements everything below; `assets/srg.schema.json` is the JSON Schema.

## Contents
1. Node types
2. Edge types
3. Numbers: truth, confidence, strength, prior
4. How values propagate
5. Modelling patterns
6. Mermaid conventions
7. JSON form and the checker
8. Explaining the graph: how, why and what if

## 1. Node types

| type | use it for | typical fields |
|---|---|---|
| `question` | what is being asked | text |
| `fact` | a state of affairs taken as established (given by the user, a document, a verified source) | confidence, source, quote |
| `evidence` | an observation, test result, exhibit or data point whose weight is being assessed | confidence, source |
| `definition` | the meaning of a term; for vague terms, its membership function | formal |
| `rule` | a law, norm, theorem, principle, standard, guideline or domain regularity | formal, source, status |
| `assumption` | something taken as true without support — always visible in the answer | confidence |
| `hypothesis` | a candidate explanation or answer (differential diagnosis, ACH hypothesis, rival reading) | prior, group |
| `claim` | an intermediate conclusion | — |
| `inference` | one reasoning step, reified so that it can be inspected and attacked | method, strength |
| `objection` | a counterargument, defence, exception, rebuttal or rival explanation | truth/confidence |
| `conclusion` | the final answer (there may be more than one) | — |
| `gap` | missing information that would change the answer | — |
| `entity` | a thing in the world (party, contract, drug, function, state, account, company) | — |
| `action` | a recommended next step, fix, test, remedy | — |
| `source` | a document, dataset, witness, outlet or account, when provenance matters | — |

One proposition per node. "The seller delivered late and the buyer complained" is two nodes. Node text is a full sentence in the user's language; IDs and types stay in English (`F1`, `R2`, `I3`, `X1`, `C1` read well).

Every `inference` node also gets a `why`: one sentence saying why this rule or method is warranted here ("the rule is strict and all its conditions are established", "no rule covers the case, but the precedent's ratio rests on a feature both cases share", "the observations need an explanation and this one accounts for all of them"). The `why` fields are what turn a derivation into an explanation.

Useful optional fields on any node: `formal` (logical or mathematical form), `status` (`given`, `derived`, `assumed`, `contested`, `rejected`, `unverified`, `open`), `role` (domain role such as `major_premise`, `asl`, `illah`, `differential`, `finding`, `sink`), `source` (ID from the `sources` list), `quote` (the exact span the node came from), `linguistic` (a label such as "largely true").

## 2. Edge types

| family | type | meaning |
|---|---|---|
| inferential | `premise` | X is a premise of inference step I (always points *into* an `inference`) |
| | `concludes` | step I yields X (always starts *at* an `inference`) |
| | `supports` | X supports Y directly; shorthand for a one-premise step. Optional `weight` |
| dialectical | `attacks` | X attacks a claim (rebut) or a premise (undermine). Optional `weight` |
| | `undercuts` | X attacks the step itself: an exception, a broken warrant, an invalid analogy |
| logical | `implies`, `contradicts`, `equivalent`, `instance_of` | logical relations; recorded and checked, not propagated |
| causal | `causes` (`sign` "+" or "-", optional `weight`), `correlates` | causal influence vs. mere association |
| evidential | `evidence_for`, `evidence_against` | probabilistic bearing on a hypothesis, with `lr` or `likelihood` |
| provenance | `derived_from` | X was copied, reported or computed from Y |
| structural | `depends_on`, `part_of`, `precedes`, `relates` (put the predicate in `label`), `answers` | semantic and structural relations |

The three attack types of structured argumentation (ASPIC+) are all expressible: *rebut* = `attacks` on a claim or conclusion, *undermine* = `attacks` on a premise, *undercut* = `undercuts` on a step. Exceptions to a rule are undercutters of the step that applies the rule.

## 3. Numbers

Two kinds of graded value must never be mixed up.

- `truth` (μ) is **vagueness**: how far a vague predicate applies. "The delay was unreasonable" can be true to degree 0.7 even when every fact about the delay is known.
- `confidence` (p) is **uncertainty**: the probability that a crisp proposition is true. "The parcel arrived on 12 May" is either true or false; p says how sure we are.

A node may carry both; its base value is μ·p (the expected truth degree). Missing values count as 1. `strength` on an inference node says how reliable the step is: 1.0 only for valid deduction from the stated premises; analogies, generalisations, abductions and expert testimony get less. `prior` belongs to hypotheses.

Choose numbers you can defend in one sentence. A coarse, honest scale beats false precision:

| value | reading |
|---|---|
| 1.0 | fully / certainly |
| 0.9 | almost fully, very likely |
| 0.75 | largely, likely |
| 0.5 | borderline, even odds |
| 0.25 | slightly, unlikely |
| 0.1 | hardly, very unlikely |
| 0.0 | not at all / certainly not |

## 4. How values propagate

With a t-norm T (default `min`), a t-conorm S (default `max`) and negation N(x) = 1 − x:

- inference step: v(I) = T( T(premises), strength ) ∧ N( S(undercutters) )
- claim or conclusion with support: v(C) = S( supporting steps and supports ) ∧ N( S(attackers) )
- leaf: its base value, reduced by attackers the same way.

With `min`, an argument is as strong as its weakest link and the strongest single line of support decides (no accrual). With `--tconorm probsum` independent arguments accrue; use it only when the supports really are independent. `product` and `lukasiewicz` t-norms are stricter than `min`.

Evidence edges feed a separate, probabilistic channel. A hypothesis with `prior` and evidence edges carrying likelihood ratios gets posterior odds = prior odds × Π LR; hypotheses sharing a `group` (mutually exclusive and exhaustive) are updated together from `likelihood` = P(E|H). The posterior then becomes the hypothesis's base value inside the argument. Multiplying likelihood ratios assumes the findings are conditionally independent; correlated findings overstate certainty.

The checker also computes a crisp labelling (IN / OUT / UNDEC) in the spirit of grounded semantics: an objection that nobody answers defeats what it attacks, however weak it is. A conclusion that is OUT or UNDEC means an objection is still open: answer it with a counter-argument, mark it `rejected` with a reason, or weaken the conclusion. Fuzzy values and crisp labels answer different questions (how strong? and is anything left unanswered?); report both when they disagree.

## 5. Modelling patterns

**Rule application (syllogism, subsumption).** `rule` and `fact` → `premise` → `inference` (method `deduction.modus_ponens` or `deduction.subsumption`) → `concludes` → `claim`. One fact node per condition of the rule makes it visible which condition is weak.

**Exception.** An `objection` with role `exception` that `undercuts` the step applying the rule, answered (or not) by facts that `attacks` the exception.

**Analogy / precedent / qiyas.** Source case, target case and the shared relevant feature as nodes; a step with method `defeasible.analogy` or `defeasible.precedent`; relevant differences as undercutters.

**Explanation (abduction).** Each rival explanation is a `hypothesis` in one `group`; observations are `evidence` with `evidence_for` / `evidence_against`. Never leave a hypothesis unchallenged when a rival exists.

**Causal claim.** Variables as `claim` or `fact` nodes; `causes` edges for the assumed causal structure; `correlates` for what was actually observed. The checker flags confounders, colliders and mediators.

**Vague predicate.** A `definition` holding the membership function (e.g. "late: μ = 0 up to 2 days, rising linearly to 1 at 10 days"), and the fact node carrying the resulting μ.

**Calculation.** A step with method `deduction.computation`; put the formula in `formal`, run it in code when code can be run, and give the result as a node.

**Unknowns.** A `gap` node for each missing fact that would change the answer, linked with `relates` (label "would decide") to the step or claim it bears on.

**Inference methods** (use `family.name`): `deduction.` modus_ponens, modus_tollens, hypothetical_syllogism, disjunctive_syllogism, syllogism, universal_instantiation, case_analysis, reductio, contraposition, induction (mathematical), algebra, computation, definition, subsumption, model_checking; `defeasible.` default, analogy, precedent, presumption, testimony; `ampliative.` induction (generalisation), abduction, statistical, bayesian; `causal.` intervention, counterfactual, mechanism; `fuzzy.` rule, aggregation; `decision.` mcdm, expected_utility.

## 6. Mermaid conventions

Use `flowchart TD`. Quote every label. Keep labels short (ID, a few words, and the values that matter).

| node | Mermaid | node | Mermaid |
|---|---|---|---|
| question | `Q1{"…"}` | hypothesis | `H1{{"…"}}` |
| fact | `F1["…"]` | claim | `K1("…")` |
| evidence | `E1[/"…"/]` | inference | `I1(("MP"))` |
| definition | `D1[\"…"\]` | objection | `X1[/"…"\]` |
| rule | `R1[["…"]]` | conclusion | `C1(["…"])` |
| assumption | `A1>"…"]` | gap / action / source | `G1("? …")` / `T1[\"…"/]` / `S1[("…")]` |

Edges:

```
F1 --> I1                     premise
I1 ==> C1                     concludes
E1 -->|supports| K1           supports
X1 -.->|attacks| C1           attacks (rebut a claim, undermine a premise)
X1 -.->|undercuts| I1         undercuts (attack the step)
A -->|causes| B               causes
A -.-|correlates| B           correlates
E1 -->|for LR 4| H1           evidence for
E2 -.->|against LR 0.3| H1    evidence against
A -->|depends on| B           other relations: depends on, part of, precedes, relates
A -.->|derived from| B        provenance
C1 -.->|answers| Q1           answers
```

Inference nodes show the method abbreviation: MP, MT, HS, DS, Syl, Sub, Cases, RAA, Ind, Calc, DMP (defeasible rule), Ana (analogy), Prec, Gen (generalisation), IBE (abduction), Bayes, CF (counterfactual), FR (fuzzy rule). Write values as `μ 0.70`, `p 0.90`, and computed support as `v 0.70`. Avoid the bare word `end` as an ID and avoid `"` inside labels.

A small example:

```mermaid
flowchart TD
    Q1{"Q1 Does the rule apply?"}
    R1[["R1 If A then B, unless E"]]
    F1["F1 A holds · p 0.90"]
    I1(("DMP · s 0.95"))
    X1[/"X1 E may apply · μ 0.30"\]
    F2["F2 Nothing points to E · p 0.80"]
    C1(["C1 B holds · v 0.80"])
    R1 --> I1
    F1 --> I1
    I1 ==> C1
    X1 -.->|undercuts| I1
    F2 -.->|attacks| X1
    C1 -.->|answers| Q1
```

`python scripts/rgraph.py render graph.json` produces a fully styled version (colours per node type, attack edges in red).

## 7. JSON form and the checker

```json
{
  "srg": "1.0",
  "title": "Short title",
  "domain": "legal",
  "question": "…",
  "nodes": [
    {"id": "R1", "type": "rule", "text": "…", "formal": "∀x (A(x) ∧ ¬E(x) → B(x))", "source": "S1"},
    {"id": "F1", "type": "fact", "text": "…", "confidence": 0.9, "source": "S2"},
    {"id": "I1", "type": "inference", "text": "apply R1", "method": "defeasible.default", "strength": 0.95},
    {"id": "C1", "type": "conclusion", "text": "…"}
  ],
  "edges": [
    {"from": "R1", "to": "I1", "type": "premise"},
    {"from": "F1", "to": "I1", "type": "premise"},
    {"from": "I1", "to": "C1", "type": "concludes"}
  ],
  "sources": [{"id": "S1", "title": "…", "url": "…", "accessed": "2026-11-29"}]
}
```

Commands (Python 3.8+, no dependencies):

```
python scripts/rgraph.py check graph.json      # errors, warnings, conclusion values
python scripts/rgraph.py explain graph.json    # walk-through scaffold, including the explanations of §8
python scripts/rgraph.py xai graph.json        # attribution, contrast, counterfactuals (--json, --target C1)
python scripts/rgraph.py render graph.json     # Mermaid (also --format dot|outline|graphml|turtle)
python scripts/rgraph.py evaluate graph.json --tnorm product --json
python scripts/rgraph.py template              # starter graph
```

Errors to fix before answering: unknown types, dangling edges, values outside [0, 1], premise edges that do not enter an inference, inference steps without premises or conclusion, and circular support (A supports B supports A). Warnings to address in the answer: over-claiming (the stated confidence exceeds what the graph supports), unsupported conclusions, contradictions accepted together, unanswered objections, confounders and colliders, evidence that shares an origin, non-deductive steps claimed at strength 1.

A warning you have dealt with in the answer (for example a confounder that the analysis itself is about) can be recorded at the top level as `"acknowledged": [{"code": "confounder", "note": "why it is handled"}]`; the checker then reports it as information with your note.

When code cannot be run, apply the same checks by hand: every step has premises and one conclusion; nothing supports itself; each conclusion's value is no higher than its weakest essential premise (under `min`); every objection is answered or conceded.

## 8. Explaining the graph: how, why and what if

A good explanation answers the questions people actually ask about a conclusion (Miller, 2019): *how did you get there*, *why this and not that*, and *what would have to be different*. The graph answers all three, and `rgraph.py explain` / `xai` computes the quantitative parts.

**How.** Walk the graph from the starting points to the conclusion in plain language, in the user's language. Name the method of each step in words ("by applying the rule to the facts", "by analogy with…", "this is the best explanation of…, because…"). Say where uncertainty enters and of which kind: a vague term, a doubtful fact, a weak step.

**Why (warrant).** For each step, say why that rule or method is the right one here — the `why` field. A reader who disagrees should be able to point at the exact step and its warrant.

**Why (attribution).** Say which premises carry the conclusion. The tool computes Shapley values: the contribution of each premise to the conclusion's degree of support, relative to the situation in which no premise is established (premise value 0). Contributions add up to the difference between the conclusion's value and its value with nothing established. Facts, evidence, assumptions, objections and uncertain rules are varied; rules and definitions held as certain background knowledge are not. Under the weakest-link reading, essential premises share the support; objections get negative contributions; a premise that carries a whole line of support alone gets more than premises that share one.

**Why not (contrast).** Name the strongest rival — the objection that came closest, the competing hypothesis, the contrary reading — and say what defeats it: a counter-argument, the base rate, a likelihood ratio, a higher-ranking norm. For hypotheses in one group the tool reports how much each piece of evidence favours one over the other.

**What if (counterfactual).** Give the smallest change that would flip the answer: the value at which a premise would push the conclusion across 0.5 (found by bisection, other premises fixed), or, for a hypothesis, the prior at which the posterior would reach 0.5. Add the missing facts (`gap` nodes) that could decide it.

Two or three short paragraphs are usually enough; a long derivation may need a numbered list. The graph is an explicit reconstruction of the argument that the reader can check step by step. Do not describe it as a record of hidden internal computation: language models can give fluent explanations that do not match what actually drove their output, which is exactly why the explanation here is tied to a graph that can be checked.

---

# File: references/management-methods.md

# Management methods

Shared by the management skills (hospital, university, startup, bank personnel, SWOT and persona analysis). Each skill adds its own domain file; this one holds the methods they have in common.

## Contents
1. Frame the decision
2. Stakeholders and constraints
3. Evidence for management claims
4. Measures, targets and gaming
5. Did the change work? Causal evaluation of interventions
6. Queues and capacity
7. Experiments, cohorts and small samples
8. Choosing among options
9. Risk registers and graded judgements
10. Decisions about people: law, data protection and fairness
11. Graph pattern

## 1. Frame the decision

Name the decision owner, the decision itself and its deadline. List the options, always including "do nothing" and "wait for better information". Separate objectives (what success means, fixed before results are seen) from constraints (budget, law, capacity, ethics). Note whether the decision can be reversed cheaply; a reversible decision can be taken on thinner evidence and revisited, while an irreversible one deserves more analysis and a staged commitment.

## 2. Stakeholders and constraints

List who is affected and what each wants: patients or customers, staff, managers, owners or funders, regulators, the public. Rank them by interest and by power to block or enable (Freeman 1984 frames management around stakeholders). Conflicting interests become `objection` nodes that the recommendation must answer or explicitly accept.

## 3. Evidence for management claims

Evidence-based management asks for the best available evidence, judged critically (Rousseau 2006; Pfeffer & Sutton 2006). In rough order of strength for questions of cause:

1. randomised trials or pilots of the intervention itself;
2. quasi-experiments with a comparison group (§5);
3. the organisation's own data, with stated definitions, denominators and dates;
4. benchmarks from comparable organisations, with their definitions checked;
5. published studies of other settings, weighed for transferability;
6. expert judgement and stakeholder testimony;
7. anecdotes, which can raise a question but cannot settle it.

Before using any figure, check its definition, numerator and denominator, the period, missing data, and whether only survivors were counted. A benchmark that defines a measure differently is not a comparison.

## 4. Measures, targets and gaming

A measure needs a definition: numerator, denominator, period, source and owner. Leading indicators move before outcomes; lagging indicators confirm them. When a measure becomes a target it tends to stop measuring what it did (Goodhart's law, in Strathern's 1997 formulation), and the more a quantitative indicator is used for social decisions, the more it is corrupted (Campbell 1979). Expect gaming: cream-skimming of easy cases, splitting work to raise counts, shifting activity across reporting periods, and behaviour aimed at thresholds. Pair every target with a counter-measure that would reveal gaming (sales with complaints and early cancellations, length of stay with readmissions, publication counts with field-normalised impact), and balance financial measures with customer, process and learning measures (Kaplan & Norton 1992).

## 5. Did the change work? Causal evaluation of interventions

A before-and-after comparison is weak evidence: seasonality, secular trends and regression to the mean (units chosen because they did badly tend to improve anyway) mimic effects. Prefer:

- **difference-in-differences**: the change in the treated unit minus the change in a comparable untreated unit, valid if their trends would have been parallel;
- **interrupted time series**: many observations before and after, modelling level and slope changes;
- **randomised or stepped-wedge rollouts**, where units start the intervention in random order.

Check for confounding (what else changed?), selection (who chose to take part?) and Simpson's paradox (an effect in every subgroup can reverse in the aggregate when the subgroups differ in size). Shadish, Cook and Campbell (2002) and Angrist and Pischke (2009) are the standard references. In the graph, draw the assumed mechanism with `causes` edges and the observed association with `correlates`, so that the checker can flag confounders.

## 6. Queues and capacity

Wherever demand arrives and waits for a limited resource (beds, clinics, tellers, support staff), use queueing arithmetic and do it in code.

- **Little's law**: L = λW. The average number in a system equals the arrival rate times the average time spent in it (Little 1961). A ward's average occupied beds equal admissions per day times the average length of stay.
- **Utilisation**: ρ = λ / (cμ) for c servers each serving at rate μ. Waiting grows without bound as ρ approaches 1, and it grows steeply well before that.
- **Erlang C** (M/M/c): with offered load a = λ/μ, the probability that an arrival must wait is
  C(c, a) = [aᶜ/c! · c/(c − a)] / [Σₖ₌₀^{c−1} aᵏ/k! + aᶜ/c! · c/(c − a)],
  and the mean wait is W_q = C(c, a) / (cμ − λ).
- **Variability**: for a single server, Kingman's approximation W_q ≈ ρ/(1 − ρ) · (c_a² + c_s²)/2 · τ shows that waiting scales with the variability of arrivals and of service as well as with utilisation (Kingman 1961). Smoothing arrivals reduces waits without adding capacity.
- **Pooling**: one shared queue for several servers waits less than separate queues with the same total capacity.
- Peaks matter more than averages: compute hour by hour or day by day when demand varies.

State the model's assumptions (Poisson arrivals, exponential service, no blocking or abandonment) as an `assumption` node, and validate against observed waits or a simulation.

## 7. Experiments, cohorts and small samples

Fix the metric, the sample size and the stopping rule before an experiment starts; checking results repeatedly and stopping at the first good moment inflates false positives. For conversion rates, a Beta–binomial model gives a posterior that small samples cannot make look certain. Analyse retention by cohort (customers or students who started in the same period) rather than in aggregate, where new arrivals hide the decay of older cohorts. Report uncertainty with every estimate.

## 8. Choosing among options

- **Expected value and decision trees** for uncertain outcomes, with the value of information: how much a study or pilot would be worth before committing.
- **Multi-criteria decision making**: weighted sums when criteria are on comparable scales; the analytic hierarchy process for eliciting weights by pairwise comparison, with a consistency ratio below about 0.10 (Saaty 1980); TOPSIS and fuzzy TOPSIS for ranking under vague ratings (`references/fuzzy-logic.md`).
- **Sensitivity**: report how far each weight can move before the ranking changes. A recommendation that flips under a small change of weights is a close call and should be presented as one.
- **Staging**: where commitment is costly, buy information first with a pilot, a reversible step or an option to expand.

## 9. Risk registers and graded judgements

Describe each risk by cause, event and consequence, with an owner. Grade likelihood and impact with stated scales or fuzzy terms (unlikely, possible, likely; minor, moderate, major) and combine them with an explicit rule base rather than by multiplying ordinal labels. Record controls as preventive or detective, the residual risk after controls, and key risk indicators that warn early.

## 10. Decisions about people: law, data protection and fairness

- **Labour law and collective agreements** of the jurisdiction set what can be decided and how (in Turkey, for example, the Labour Law No. 4857; in the EU, national law implementing the directives). Check them before recommending changes to pay, hours or dismissals.
- **Data protection**: a lawful basis, purpose limitation and data minimisation (EU GDPR; Turkey's Law No. 6698 on the Protection of Personal Data, KVKK). Health data, union membership and similar categories need special care; solely automated decisions with significant effects on people are restricted (GDPR Art. 22).
- **Fairness**: compare like with like before concluding that a group is treated differently, and check for Simpson's paradox. A common screen for adverse impact is a selection rate for a group below four fifths of the highest group's rate (US Uniform Guidelines, 29 CFR 1607.4(D)); it is a screen, not proof. The EU Pay Transparency Directive (2023/970) adds pay reporting and joint pay assessments where an unexplained gender pay gap of at least 5% persists; check its national transposition.
- In examples and reports, describe people in aggregate; never expose an identifiable individual.

## 11. Graph pattern

The decision is the `question`; options are `hypothesis` nodes in one group or `claim` nodes; criteria and rules of thumb are `rule` or `definition` nodes, graded where they are vague; dated data are `fact` or `evidence` nodes with their sources; calculations are `deduction.computation` steps with the formula in `formal`; mechanisms are `causes` edges; stakeholder concerns are `objection` nodes; unknowns that would change the choice are `gap` nodes; the recommendation is a `conclusion` with its confidence and the condition that would reverse it; next steps are `action` nodes with an owner and a date.

## References

Angrist, J. D., & Pischke, J.-S. (2009). *Mostly Harmless Econometrics*. Princeton University Press. · Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning, 2*(1), 67–90. · Freeman, R. E. (1984). *Strategic Management: A Stakeholder Approach*. Pitman. · Kaplan, R. S., & Norton, D. P. (1992). The balanced scorecard: Measures that drive performance. *Harvard Business Review, 70*(1), 71–79. · Kingman, J. F. C. (1961). The single server queue in heavy traffic. *Mathematical Proceedings of the Cambridge Philosophical Society, 57*(4), 902–904. · Little, J. D. C. (1961). A proof for the queuing formula L = λW. *Operations Research, 9*(3), 383–387. · Pfeffer, J., & Sutton, R. I. (2006). Evidence-based management. *Harvard Business Review, 84*(1), 62–74. · Rousseau, D. M. (2006). Is there such a thing as "evidence-based management"? *Academy of Management Review, 31*(2), 256–269. · Saaty, T. L. (1980). *The Analytic Hierarchy Process*. McGraw-Hill. · Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and Quasi-Experimental Designs for Generalized Causal Inference*. Houghton Mifflin. · Strathern, M. (1997). "Improving ratings": Audit in the British university system. *European Review, 5*(3), 305–321.

---

# File: references/nlp-extraction.md

# From text to graph

Most reasoning starts from text: a question, a contract, a patient history, an annual report, a news post, a rulebook, a code comment. Errors made while reading propagate through everything after it, so the extraction step deserves the same rigour as the logic.

## Contents
1. The extraction pass
2. Signals worth catching
3. Ambiguity
4. Attribution and evidentiality
5. Faithfulness checks
6. Language notes

## 1. The extraction pass

1. **Segment** the text into atomic propositions: one subject, one predicate, one time. Split coordinated clauses; keep the conditions of a rule together with the rule.
2. **Resolve reference.** Replace pronouns and descriptions ("the latter", "the company", "he") with the entity they denote. Create `entity` nodes for parties, objects and systems that several propositions mention.
3. **Normalise.** Dates to ISO 8601 (resolve "last Tuesday" against a stated reference date, or flag it), amounts with units (SI) and currencies (ISO 4217, with the date of any exchange rate), names to one canonical form with aliases.
4. **Extract relations** as subject–predicate–object triples where the structure matters (owns, signed, prescribed, calls, reported), using `relates` edges with a `label`.
5. **Classify** each proposition: fact, evidence, rule, definition, assumption, claim, question. A statement in a source is evidence that something is so; it becomes a fact only when you have reason to accept it.
6. **Anchor**: keep the exact span in `quote` for anything taken from a document.

## 2. Signals worth catching

- **Argument markers.** Premise: because, since, given that, as, for. Conclusion: therefore, thus, hence, so, consequently, it follows. Contrast: however, but, although, nevertheless — often the start of an objection.
- **Conditionals.** if, only if, unless (= if not), provided that, in case, except where. "Only if" reverses the arrow of "if".
- **Modality.** Deontic: must, shall, is required to, may, is entitled to, must not. Epistemic: might, could, probably, likely, appears, suggests. Deontic modality goes into rule nodes; epistemic modality becomes confidence.
- **Negation and its scope.** not, no, never, without, fail to, lack; "not all" ≠ "all … not".
- **Quantifiers and generics.** all, every, any, most, many, some, few, none, numbers, and bare plurals ("Directors owe duties") that may tolerate exceptions.
- **Time.** before, after, within, no later than, until, from … to, durations, deadlines, and the reference time of every tense.
- **Vague terms.** reasonable, material, significant, substantial, promptly, adequate, high, elevated, mild, frequent, likely. Each needs a definition node or an explicit judgement.
- **Hedges and boosters.** "clearly", "undoubtedly", "it is well known" signal a claim the author did not support; they are not evidence.

## 3. Ambiguity

Lexical (a word with several senses), syntactic (attachment: "the officer saw the man with the binoculars"), scope (quantifiers and negation), referential (which "it"), and pragmatic (implicature, irony). When an ambiguity matters to the answer, write each reading as its own `hypothesis` (one group), say which the context favours and why, and, if nothing decides, answer for each reading or ask.

## 4. Attribution and evidentiality

Keep who-said-it with what-was-said. "The seller claims the goods were delivered" is evidence of a claim by the seller, not the fact of delivery. Reported speech, allegations, quotes from social media and statements in pleadings stay attributed (`source` field, `derived_from` edges) until corroborated. Independent corroboration raises confidence; copies of one origin do not.

## 5. Faithfulness checks

Before reasoning further, check that:

- no node says more than its `quote` (no added numbers, causes, intentions or dates);
- every number, date and name was copied exactly;
- every pronoun and abbreviation was resolved;
- every vague term and every reported claim is flagged;
- nothing in the conclusion depends on a sentence that was misread (re-read the critical premises in the source).

## 6. Language notes

- Answer in the user's language and keep the original wording of key terms in `quote`, especially for legal and religious texts where the translation itself is an interpretation.
- **Turkish**: the past suffix -DI reports a directly known event, while -mIş usually marks hearsay or inference ("gelmiş": "he apparently / reportedly came"); treat -mIş statements as reported, with lower confidence. Negation is the verbal suffix -mA- ("gelmedi"). In legal Turkish "-mek zorundadır" and "-mekle yükümlüdür" express obligation, "-ebilir" is ambiguous between permission and possibility, and "ancak", "fakat", "ama" introduce exceptions or contrasts.
- **Arabic and fiqh terminology**: wājib, mandūb, mubāḥ, makrūh and ḥarām are graded deontic categories; ṣaḥīḥ, fāsid and bāṭil are validity categories. Keep the two scales in separate nodes.
- **Legal English**: "shall" usually means "must"; "may" grants a permission or a discretion; "including" introduces a non-exhaustive list; "and/or" should be resolved explicitly.
