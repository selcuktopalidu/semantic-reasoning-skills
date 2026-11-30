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
