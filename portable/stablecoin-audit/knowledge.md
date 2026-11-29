# Knowledge file for stablecoin-audit
Reference material for the stablecoin-audit instructions, from https://github.com/selcuktopalidu/semantic-reasoning-skills. Each section below is one file of the skill.

---

# File: references/audit-checklists.md

# Code audit checklists

## Contents
1. Threat modelling
2. OWASP Top 10:2025
3. CWE quick map
4. Correctness checklist
5. Concurrency checklist
6. Language and platform pitfalls
7. Contracts, Hoare triples and loop invariants
8. Taint analysis by hand
9. Severity and confidence
10. Finding template and fix review

## 1. Threat modelling

Draw the data-flow: external actors, processes, data stores, data flows and trust boundaries. For each element ask the STRIDE questions: Spoofing (can someone pretend to be another principal?), Tampering (can data or code be modified?), Repudiation (can an action be denied for lack of evidence?), Information disclosure, Denial of service, Elevation of privilege. Each yes is a candidate finding to verify in the code.

## 2. OWASP Top 10:2025

A01 Broken Access Control (now including server-side request forgery); A02 Security Misconfiguration; A03 Software Supply Chain Failures; A04 Cryptographic Failures; A05 Injection; A06 Insecure Design; A07 Authentication Failures; A08 Software or Data Integrity Failures; A09 Security Logging and Alerting Failures; A10 Mishandling of Exceptional Conditions. The categories group many CWEs; cite the specific CWE in each finding.

## 3. CWE quick map

| defect | CWE |
|---|---|
| SQL injection | CWE-89 |
| OS command injection | CWE-78 |
| code injection (eval and similar) | CWE-94 |
| cross-site scripting | CWE-79 |
| path traversal | CWE-22 |
| server-side request forgery | CWE-918 |
| XML external entities | CWE-611 |
| deserialisation of untrusted data | CWE-502 |
| missing authorisation | CWE-862 |
| authorisation bypass through a user-controlled key (IDOR) | CWE-639 |
| improper authentication | CWE-287 |
| cross-site request forgery | CWE-352 |
| open redirect | CWE-601 |
| hard-coded credentials | CWE-798 |
| broken or risky cryptographic algorithm | CWE-327 |
| insufficiently random values | CWE-330 |
| sensitive information in logs | CWE-532 |
| information exposure through error messages | CWE-209 |
| improper input validation | CWE-20 |
| race condition | CWE-362 |
| uncontrolled resource consumption | CWE-400 |
| integer overflow or wraparound | CWE-190 |
| NULL pointer dereference | CWE-476 |
| use after free | CWE-416 |
| out-of-bounds read / write | CWE-125 / CWE-787 |

## 4. Correctness checklist

Inputs: empty, one element, maximum size, negative, zero, NaN and infinity, Unicode and normalisation, very long strings, duplicates, unsorted data. Arithmetic: overflow, truncation, rounding mode, money in floating point, division by zero. Time: time zones, daylight-saving transitions, leap years and seconds, clock skew, monotonic versus wall-clock time. Errors: exceptions swallowed or logged and ignored, partial writes without rollback, retries without idempotency, error paths that skip cleanup, fail-open defaults. Resources: files, sockets, connections and locks released on every path. State: caches invalidated, global mutable state, initialisation order. API use: return values checked, documented preconditions respected, deprecated behaviour.

## 5. Concurrency checklist

Shared mutable data without synchronisation; check-then-act sequences (exists → create, read → modify → write); lock ordering (two locks taken in opposite orders deadlock); holding a lock across I/O or callbacks; async tasks cancelled mid-update; double-checked locking without proper memory semantics; non-atomic counters; database transactions at too weak an isolation level for the invariant they protect.

## 6. Language and platform pitfalls

- **Python**: mutable default arguments; late-binding closures in loops; `is` used for value equality; float equality; `pickle` and unsafe `yaml.load` on untrusted data; `subprocess` with `shell=True` and interpolated strings; string-formatted SQL.
- **JavaScript / TypeScript**: `==` coercion; prototype pollution through recursive merges; unhandled promise rejections; `this` binding; `innerHTML` and `dangerouslySetInnerHTML`; regular expressions with catastrophic backtracking.
- **Java / Kotlin**: `equals` without `hashCode`; resources without try-with-resources; Java serialisation of untrusted data; XML parsers with external entities enabled.
- **C / C++**: undefined behaviour, buffer overflows, use after free, integer promotions and sign conversions, unchecked `malloc`, format strings.
- **Go**: unchecked errors; nil maps; goroutine leaks; loop-variable capture in closures before Go 1.22 (per-iteration variables since 1.22).
- **SQL**: NULL semantics in comparisons and aggregates; implicit type conversions; missing indexes behind timeouts; isolation anomalies.
- **Solidity**: reentrancy (apply checks–effects–interactions or a guard); unchecked return values of low-level calls; `tx.origin` for authorisation; `delegatecall` to untrusted code; integer overflow before 0.8; reliance on `block.timestamp`; unbounded loops over user-controlled arrays; oracle price manipulation.

## 7. Contracts, Hoare triples and loop invariants

For a function write {P} f {Q}: what must hold on entry, what is guaranteed on exit, and what never changes. For a loop find an invariant I that holds before the loop, is preserved by each iteration, and together with the exit condition implies the postcondition; for termination, a variant that decreases in a well-founded order. A loop whose invariant cannot be stated is a good place to look for bugs. Property-based tests (generating many inputs and checking the invariant) turn the contract into an executable check.

## 8. Taint analysis by hand

1. List the sources: request parameters, headers, cookies, files, environment, messages, database fields written by users, outputs of other services.
2. List the sinks for each defect class (§3).
3. For each source, follow assignments, function arguments, return values, collections and object fields to every sink it reaches; note each transformation.
4. At each sink ask whether the data is neutralised for that sink's context (parameterised query, argument array without a shell, contextual output encoding, path canonicalisation and allow-list, URL allow-list, safe deserialiser).
5. Record the path as evidence nodes (location and quoted code) linked by `relates` edges; the finding's `why` names the violated rule ("untrusted input reaches a query string without parameterisation").

## 9. Severity and confidence

Severity combines impact (confidentiality, integrity, availability, safety, money) and likelihood (reachability from an untrusted source, authentication needed, complexity). A fuzzy rule base works well when the user wants a graded score; use CVSS v4.0 when a standard score is required. Confidence: confirmed (reproduced by a test or tool), likely (clear path, mitigation ruled out by reading), possible (path depends on unverified configuration or input).

## 10. Finding template and fix review

Title; CWE; location (file:line); quoted code; failing scenario; impact; likelihood and preconditions; mitigations checked; confidence; minimal fix; regression test; related call sites. To review a fix: does it remove the root cause rather than one symptom, cover every call site, keep behaviour for valid input, and come with a test that failed before and passes after?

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

---

# File: references/smart-contract-security.md

# Smart contract and on-chain security

Shared by the blockchain audit skills. The general method (threat model, taint analysis, contracts, severity, finding template) is in `references/audit-checklists.md`; this file adds what is specific to code that runs on a public chain.

## Contents
1. Evidence to collect before reading code
2. The execution model in brief
3. OWASP Smart Contract Top 10:2026
4. Defect families and what to check
5. Token and account standards
6. Oracles
7. Upgradeability and privileged roles
8. Invariants and three ways to check them
9. Off-chain dependencies: keys, signing interfaces, custodians, bridges
10. Tools as evidence
11. Severity of on-chain findings
12. Defensive boundary and disclosure

## 1. Evidence to collect before reading code

Chain and network; contract addresses; verified source that matches the deployed bytecode, with compiler version and settings; for a proxy, the implementation and admin addresses read from the EIP-1967 storage slots; constructor and initializer arguments; the holder of every privileged role (owner, admin, minter, pauser, agent) and whether it is an externally owned account, a multisig (m of n) or a timelock (delay); deployment scripts; earlier audits and the status of their fixes; the documents that state what the system promises (white paper, offering documents, terms); and the off-chain parties it relies on (oracle operators, custodians, keepers, relayers, transfer agents). Each item is an `evidence` node with its source. A claim about deployed behaviour needs the deployed code, not the repository's main branch.

## 2. The execution model in brief

- Every `public` or `external` function can be called by anyone, directly, with any arguments, in any order, and combined with other calls in one transaction. A restriction enforced only by a website or app is not a control.
- `msg.sender` is the immediate caller; `tx.origin` is the account that started the transaction and must not be used for authorisation.
- An external call hands control to the callee, which may call back before the caller has finished (reentrancy, including read-only reentrancy through view functions that read half-updated state).
- `delegatecall` runs another contract's code on the caller's storage; proxies depend on it, so storage layouts must line up across versions.
- A transaction is atomic: a revert undoes all of it. Low-level calls report failure by returning `false`, not by reverting.
- Solidity 0.8 and later revert on overflow except inside `unchecked` blocks. Division truncates and there is no floating point, so the rounding direction is a design decision; ERC-4626, for example, asks vaults to round in their own favour.
- Pending transactions are public, so the order in which they are included can be exploited (front-running, sandwiching, other forms of miner or maximal extractable value).
- Block timestamps and other block data are chosen or known by block producers, so they are not a source of randomness.
- Since EIP-6780 (2024), `SELFDESTRUCT` deletes a contract only when it is called in the transaction that created it; designs that relied on deleting and redeploying contracts no longer work.
- Loops over arrays that users can lengthen can exceed the block gas limit and block a function for everyone.

## 3. OWASP Smart Contract Top 10:2026

SC01 Access Control Vulnerabilities; SC02 Business Logic Vulnerabilities; SC03 Price Oracle Manipulation; SC04 Flash Loan–Facilitated Attacks; SC05 Lack of Input Validation; SC06 Unchecked External Calls; SC07 Arithmetic Errors (Rounding and Precision); SC08 Reentrancy Attacks; SC09 Integer Overflow and Underflow; SC10 Proxy and Upgradeability Vulnerabilities. The archived 2025 edition also listed insecure randomness and denial of service, which remain worth checking. The list is about contract code; losses through stolen keys, compromised signing interfaces or phishing need the checks of §9 as well. Cite the category and, where one fits, the CWE.

## 4. Defect families and what to check

- **Access control.** For every state-changing function: who may call it, how that is enforced, and how the role was assigned. Unprotected initializers on proxies and on bare implementations; one-step ownership transfers; roles that cannot be revoked. For signature-based authorisation: a nonce, the chain id, the verifying contract and a deadline in what is signed; a library that rejects malleable signatures; `ecrecover` returning the zero address on failure.
- **Business logic.** The protocol's invariants (§8) and its order of steps: can a step be skipped, repeated or taken out of order? Share and asset accounting, the order in which fees accrue, and first-depositor (donation) attacks on vaults.
- **Flash loans.** Any check that depends on a balance, a price or a vote count observable within one transaction can be met with borrowed capital; use snapshots or checkpoints, not current balances.
- **Input validation.** Zero addresses and amounts, mismatched array lengths, and bounds on parameters an administrator can set (a fee with no cap).
- **External calls.** Return values of low-level calls and of tokens that return nothing (use a safe-transfer wrapper); callbacks from token standards with hooks; pull rather than push payments, so that one failing recipient cannot block the rest.
- **Arithmetic.** Rounding direction; division before multiplication; tokens with different decimals (6 against 18); casts from signed to unsigned (a negative `int256` becomes a huge `uint256`) and narrowing casts.
- **Reentrancy.** Checks, then effects, then interactions; guards that cover every function sharing the state; cross-contract and read-only reentrancy.
- **Randomness and ordering.** Verifiable randomness or commit–reveal instead of block data; slippage limits and deadlines on trades.
- **Denial of service.** Unbounded loops; a single external call whose failure stops the system; reliance on a token that can freeze addresses.
- **Bridges.** How messages are verified, replay across chains, and who controls the validator or signer set.

## 5. Token and account standards

- **ERC-20.** Missing return values; fee-on-transfer and rebasing tokens that break "received equals sent"; the approve race; unlimited approvals; tokens whose issuer can pause or blocklist.
- **EIP-712 and ERC-2612.** Typed data with a domain (name, version, chain id, verifying contract) that prevents replay across contracts and chains; permit lets an off-chain signature set an allowance, which makes it a favourite of phishing pages.
- **ERC-4626.** Tokenised vaults: preview functions, rounding that favours the vault, and inflation of the share price by donations to an empty vault.
- **ERC-3643.** Permissioned tokens for regulated assets: an identity registry, a compliance module consulted on transfers, and agent roles that can freeze, force-transfer and recover tokens.
- **ERC-4337.** Account abstraction through user operations, an entry point contract, bundlers and paymasters.
- **EIP-7702.** Part of the Pectra upgrade (2025): an externally owned account can delegate its code to a contract; a malicious delegation gives that contract control of the account.

## 6. Oracles

- A spot price read from an automated market maker can be moved within one transaction; prefer time-weighted prices or independent feeds, and check liquidity depth.
- Pushed price feeds: check the update time against the feed's heartbeat, that the answer is positive, the decimals, and on rollups the sequencer-uptime feed; decide in advance what happens when the feed is stale (pause, fall back, revert) and fail closed.
- Feeds for off-chain values (net asset value, proof of reserves): who computes and publishes them, how often, under whose signature, with what deviation threshold. An on-chain value is only as good as the process behind it.

## 7. Upgradeability and privileged roles

Patterns: transparent proxies, UUPS proxies (upgrade logic in the implementation), beacons and diamonds. Check that the implementation cannot be initialised by a stranger, that storage layouts stay compatible across versions (append only, gaps, or namespaced storage as in ERC-7201), that the upgrade function is authorised, who holds the admin key, and whether a timelock gives users time to exit before an upgrade takes effect. List every emergency power (pause, freeze, force transfer, mint, change of fees or rates) with its holder and safeguards. A power that is intended is still a trust assumption, and users must be told about it; report it as such rather than leaving it out.

## 8. Invariants and three ways to check them

Write the invariants before reading the code: conservation (balances sum to the total supply), solvency (assets cover liabilities), backing (supply never exceeds reserves), monotonicity (the share price falls only on recorded losses), access (only a given role changes a given parameter), liveness (users can always withdraw while the system is not paused, and a pause can be lifted), and bounds on parameters.

Check each one three ways:

1. **By reading.** For each function, argue that it preserves the invariant: a Hoare-style argument from its `require` statements (preconditions) to its effects.
2. **By tests.** Invariant and fuzz tests (Foundry, Echidna) call the contract in random sequences and check the property after every call.
3. **By model checking.** Abstract the protocol into a state machine for `scripts/model_audit.py`: control states for its phases, small integer variables for balances counted in units, one transition per external function whose guard copies the `require` statements and whose effect copies the state changes, the invariants as conditions, and bounds that keep the search finite. Every reported trace is a shortest sequence of calls that breaks a property; turn it into a unit test against the real code. The abstraction is an `assumption` (model fidelity) and stays a `gap` until a test reproduces the trace.

```json
{
  "kind": "efsm", "name": "Mint and redeem", "initial": "operating",
  "variables": {"supply": 0, "reserves": 0, "in_transit": 0},
  "bounds": {"supply": [0, 2], "reserves": [0, 2], "in_transit": [0, 1]},
  "transitions": [
    {"id": "t1", "from": "operating", "to": "operating", "event": "deposit_initiated",
     "guard": [["in_transit", "==", 0]], "effect": [["in_transit", "+=", 1]]},
    {"id": "t2", "from": "operating", "to": "operating", "event": "mint",
     "guard": [["supply", "<", {"var": "reserves"}]], "effect": [["supply", "+=", 1]]}
  ],
  "invariants": [{"id": "inv1", "text": "supply never exceeds reserves",
                  "condition": [["supply", "<=", {"var": "reserves"}]]}]
}
```

A sum such as reserves plus deposits in transit is tracked as its own variable, updated by every transition that changes either part.

## 9. Off-chain dependencies: keys, signing interfaces, custodians, bridges

- **Keys.** Who holds each privileged key, on what device, under what threshold; whether the signers are independent; records of key ceremonies; rotation and revocation.
- **Signing interfaces.** A multisig is as strong as what its signers actually see. In February 2025 attackers who had compromised the Safe{Wallet} front end through a developer's machine led Bybit's signers to approve a transaction that replaced the wallet's implementation contract, and about 401,000 ETH, roughly $1.46 billion, left its cold wallet. The interface is part of the attack surface, and a hardware signer helps only if it shows what is being signed.
- **Custodians, banks and transfer agents.** Agreements, segregation of client assets, attestations; their failure happens off the chain but is part of the risk.
- **Bridges and wrapped assets.** Whose keys or proofs secure them.
- **Software supply chain.** Packages that a dApp or wallet loads at run time; in December 2023 a malicious release of Ledger's Connect Kit library, published after a former employee's account was phished, put a wallet drainer on the sites that used it.

## 10. Tools as evidence

Static analysis (Slither), property-based fuzzing (Echidna, Foundry invariant tests), symbolic execution (Mythril) and formal verification (the Solidity SMTChecker, Certora) find candidates and sometimes proofs. Record the tool, version and configuration, and treat each result as evidence to verify, never as a finding in itself.

## 11. Severity of on-chain findings

Impact: direct loss of funds, permanent or temporary freezing of funds, insolvency, governance takeover, broken compliance, griefing. Likelihood: who can trigger it (anyone, any holder, a privileged role, only with a stolen key), the capital or timing it needs, and its preconditions. Bug-bounty severity schemes rank direct theft, permanent freezing and insolvency as critical. A finding that needs a privileged role is reported with the role's holder and safeguards, as a trust assumption the users carry.

## 12. Defensive boundary and disclosure

Demonstrate a defect with a failing test on a local chain or a local fork, never with a transaction on a live network; do not write attack scripts against deployed contracts. For a live vulnerability in someone else's contract, use the project's security contact or bug bounty and coordinated disclosure, and if funds are at immediate risk say so plainly and point to the project's emergency procedures through its official channels.

---

# File: references/stablecoin-audit.md

# Auditing stablecoins

## Contents
1. What kind of stablecoin
2. "Fully backed" is two claims
3. Reserve analysis
4. Issuance and redemption controls in code
5. The peg, redemption and runs
6. Crypto-collateralised designs
7. Algorithmic and synthetic designs
8. Regulatory frames (verify the current text)
9. Attestations, audits and what they do not cover
10. Graph pattern and checklist

## 1. What kind of stablecoin

- **Fiat-backed.** A claim on an issuer that holds cash and short-dated government debt.
- **Commodity-backed.** A claim on an issuer that holds a commodity, usually gold; check whether the metal is allocated and identified.
- **Crypto-collateralised.** Debt positions over-collateralised by other crypto-assets, with liquidations when the collateral falls.
- **Algorithmic.** Supply managed by a mechanism, often with a sister token, without full external backing. Terra's UST lost its peg and collapsed in May 2022.
- **Synthetic or hedged.** A crypto position hedged with derivatives, exposed to funding rates, exchanges and custodians.

The risk questions differ by type; settle the type before anything else.

## 2. "Fully backed" is two claims

1. **Assets.** The reserves are sufficient, eligible under the applicable rule, liquid when redemptions come, unencumbered, and held for the holders rather than for the issuer's other creditors.
2. **Issuance.** Tokens are created only against funds actually received and destroyed when redeemed, on every chain where the token exists, by every party that can mint.

Reports and attestations speak to the first claim at a date. The second is a property of code and operations and needs evidence of its own: the contracts, the minting procedure and a check of the invariants over the whole flow.

## 3. Reserve analysis

Compute, in code and from dated sources:

- **coverage** = reserves ÷ tokens outstanding, in total and by asset class;
- **eligible coverage** = eligible reserves ÷ tokens outstanding, where eligibility is the applicable rule's list (§8), not the issuer's description;
- a **liquidity ladder**: what can be turned into cash on day 0, day 1 and day 7, against plausible redemptions on a bad day;
- **concentration** by bank and custodian, **maturities** and interest-rate risk (a bond sold before maturity can realise a loss), **encumbrance** (pledged, lent or reused assets), **segregation** and bankruptcy remoteness;
- **supply across chains**: native tokens on each chain plus bridged representations, each counted once (a bridged token is a claim on native tokens locked elsewhere).

A coverage above 100 % says nothing about eligibility or liquidity; report each separately.

## 4. Issuance and redemption controls in code

Mint authority (who can mint, per-minter allowances, caps, multisig and delay), burn on redemption, pause, freeze and blocklist (and the legal basis for using them), upgradeability, rescue functions, and cross-chain issuance (burn-and-mint messaging versus lock-and-mint bridges, and who controls the messages). The central invariant is that supply never exceeds settled reserves. Model the flow — deposit initiated, deposit settled, mint, deposit reversed, redemption, cross-chain transfer — as a state machine for `scripts/model_audit.py`, with the invariant declared, and turn every counterexample trace into a test against the contract. Fast-minting against deposits that have not settled, and minting on one chain before the burn on another is final, are typical places where the invariant breaks.

## 5. The peg, redemption and runs

There are two markets. In the primary market, verified clients mint and redeem with the issuer at par, subject to minimums, fees and timing. In the secondary market, everyone else trades on exchanges. Arbitrage between them holds the price near par only while redemption is credible and accessible; when holders doubt it, they run, as depositors do in the model of Diamond and Dybvig (1983). Gorton and Zhang (2023) compare stablecoins with the private bank notes of the free-banking era. In March 2023 USDC traded well below one dollar after its issuer disclosed that about $3.3 billion of its reserves were held at Silicon Valley Bank, which had just failed; Liu, Makarov and Schoar (2023) trace the run on TerraUSD. Check who can redeem, the minimum, the fee, the speed and any gates; whether the liquidity ladder covers a plausible run; and the coin's peg history.

## 6. Crypto-collateralised designs

Collateral ratio and liquidation threshold; the oracles and their failure modes; the liquidation mechanism (auctions, keepers) and how it behaves when prices gap faster than liquidations can run; bad debt and the backstop that absorbs it (surplus buffer, dilution of a governance token); collateral concentration, including collateral that is itself a fiat-backed stablecoin, which brings that issuer's risks with it. Klages-Mundt et al. (2020) set out the economics.

## 7. Algorithmic and synthetic designs

A mechanism that defends the peg by issuing a sister token works only while that token keeps its value. When the peg slips, the mechanism issues more of the sister token, its price falls, and the defence weakens just when it is needed; this reflexive loop is the "death spiral". For hedged designs, list every dependency: funding rates (which can turn negative), the exchanges that hold the hedge, the custodians that hold the collateral.

## 8. Regulatory frames (verify the current text)

- **United States: the GENIUS Act**, signed on 18 July 2025. Permitted payment stablecoin issuers must hold identifiable reserves at least one to one in specified assets: US currency, demand deposits at insured depository institutions, Treasury bills, notes or bonds with a remaining maturity of 93 days or less, certain repurchase agreements, government money market funds, and similar government-issued assets approved by the regulators. Reserves may not be pledged or reused except in limited cases, and issuers may not pay holders interest or yield for holding the coin. The Act takes effect on the earlier of 18 January 2027 and 120 days after the final implementing regulations.
- **European Union: MiCA**, Regulation (EU) 2023/1114. E-money tokens are issued at par value and on the receipt of funds, and redeemed at any time at par value (Art. 49); interest may not be granted on e-money tokens (Art. 50) or asset-referenced tokens (Art. 40); holders of asset-referenced tokens have a right of redemption at all times (Art. 39).
- **Elsewhere.** Fix the user's jurisdiction and verify its rules; mark what you could not verify.

## 9. Attestations, audits and what they do not cover

An attestation reports, at a point in time, on a statement by management about the reserves. It does not show the composition between attestation dates, encumbrances it was not asked about, or the issuer's other liabilities. An audit of the financial statements covers a period and the whole balance sheet. For each report record the accountant, the standard, the date, exactly what was examined, and any qualification.

## 10. Graph pattern and checklist

Facts from the report (amounts by asset class, date, supply) feed `deduction.computation` steps (formula in `formal`) that conclude coverage claims; the eligibility rule turns total coverage into eligible coverage. Model-checking traces are `evidence` with role `trace`, which together with the model-fidelity `assumption` and the invariant `rule` feed a `deduction.model_checking` step. Objections ("the extra assets are high quality", "only trusted partners can fast-mint") are answered by evidence or left visibly open. Gaps: composition between report dates, liabilities, the legal standing of holders in insolvency.

Checklist: design type; dated supply on every chain; reserves by class, custodian and maturity; total and eligible coverage; liquidity ladder; encumbrance and segregation; mint authority, allowances, caps, pause, freeze, upgrades, bridges; the issuance invariant model-checked and tested; redemption terms and peg history; the attestation's scope and date; the applicable rules.
