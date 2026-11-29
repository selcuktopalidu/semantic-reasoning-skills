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
