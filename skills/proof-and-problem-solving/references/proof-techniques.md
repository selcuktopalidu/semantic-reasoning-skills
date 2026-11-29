# Proof techniques and problem-solving reference

## Contents
1. Templates by goal form
2. Induction done right
3. Analysis: ε–δ and limits
4. Toolboxes: inequalities, counting, number theory, algebra
5. Invariants, monovariants and the extremal principle
6. Catalogue of errors
7. Verification in code and in a proof assistant
8. Science problems: checks that catch most mistakes
9. Graph pattern for a proof

## 1. Templates by goal form

| goal | template |
|---|---|
| P → Q | Assume P. … Hence Q. |
| P → Q by contraposition | Assume ¬Q. … Hence ¬P. |
| ¬P or P → Q by contradiction | Assume P (and ¬Q). … Contradiction. |
| ∀x ∈ A, P(x) | Let x ∈ A be arbitrary. … Hence P(x). Since x was arbitrary, ∀x P(x). |
| ∃x ∈ A, P(x) | Let x = (explicit witness). Check x ∈ A and P(x). |
| ∃! x | Existence as above; then assume P(x), P(y) and show x = y. |
| P ↔ Q | (⇒) … (⇐) … |
| A = B for sets | Show A ⊆ B and B ⊆ A, each with an arbitrary element. |
| P ∨ Q | Assume ¬P and derive Q (or split into cases). |
| ¬∀x P(x) | Exhibit a counterexample. |

## 2. Induction done right

Weak induction: base case P(n₀); inductive step ∀n ≥ n₀ (P(n) → P(n + 1)). Strong induction: assume P(k) for all n₀ ≤ k ≤ n, prove P(n + 1); several base cases may be needed when the step reaches back more than one place. Structural induction follows the constructors of the objects (formulas, trees, lists).

Checks: the base case really is proved and is the right one; the step uses only the hypothesis and never P(n + 1) itself; the step is valid for the smallest n it is applied to (the "all horses are the same colour" error fails exactly at n = 1 → 2); strengthening the statement often makes the step go through.

## 3. Analysis

Limits: for every ε > 0 there is δ > 0 (or N) such that …; write the quantifiers in that order and pick δ as a function of ε. Continuity and differentiability are hypotheses of most theorems: the mean value theorem needs continuity on [a, b] and differentiability on (a, b); exchanging limit and integral needs uniform convergence or dominated or monotone convergence; term-by-term differentiation of a series needs uniform convergence of the derivatives.

## 4. Toolboxes

Inequalities: AM–GM (equality iff all terms are equal), Cauchy–Schwarz (Σaᵢbᵢ)² ≤ (Σaᵢ²)(Σbᵢ²), Jensen for convex f: f(Σwᵢxᵢ) ≤ Σwᵢ f(xᵢ), rearrangement, Hölder, Schur, tangent-line tricks, homogenisation, SOS. Always state when equality holds.

Counting: sum and product rules, bijections, double counting (count one set in two ways), inclusion–exclusion, pigeonhole (n + 1 objects in n boxes), stars and bars, recurrences and generating functions.

Number theory: divisibility and the division algorithm, gcd and Bézout, congruences, Fermat's little theorem (aᵖ ≡ a mod p), Euler's theorem (a^φ(n) ≡ 1 mod n for gcd(a, n) = 1), the Chinese remainder theorem, parity and modular obstructions (squares mod 3, 4, 8), infinite descent.

Algebra and linear algebra: factor and compare coefficients, Vieta's formulas, substitution and symmetry, rank–nullity, eigenvalues for iterated maps, determinants and invertibility.

## 5. Invariants, monovariants and the extremal principle

For a process: find a quantity that never changes (invariant) to show a state is unreachable, or one that strictly decreases in a well-ordered set (monovariant) to show the process stops. For existence: take an extremal object (smallest, largest, leftmost, minimal counterexample) and show it has the property, or derive a contradiction from its minimality.

## 6. Catalogue of errors

Assuming the conclusion; proving the converse; affirming the consequent; a quantifier swap (∀∃ vs ∃∀); unchecked hypotheses of a cited theorem; division by a quantity that can be zero; squaring both sides of an equation and keeping extraneous roots; multiplying an inequality by a quantity of unknown sign; cancelling in modular arithmetic without coprimality; treating ∞ as a number; exchanging limits without justification; missing cases (n = 0, n = 1, the empty set, equal points, degenerate triangles); "WLOG" that breaks the symmetry it relies on; induction without a valid base case; circular definitions; a picture taken as proof; confusing "for some" with "for all"; numerical evidence offered as proof.

## 7. Verification in code and in a proof assistant

Sympy: `simplify(lhs - rhs) == 0` for identities (a zero result is evidence, a non-zero result needs a closer look); `solve`, `limit`, `series`, `integrate` for checks; brute force over small cases to test a conjecture or find a counterexample.

Lean 4 with Mathlib: state the theorem and try the automation (`decide` for finite facts, `norm_num` for arithmetic, `ring` for commutative ring identities, `linarith` and `nlinarith` for linear and some nonlinear inequalities, `simp`, `omega` for linear integer arithmetic). A proof checked by Lean is a certificate; say which statement was checked, since a formal statement can differ subtly from the informal one.

## 8. Science problems

1. Draw the situation and list the knowns with units; state the model and its idealisations.
2. Choose the governing principles (conservation of energy, momentum, charge, mass; Newton's laws; thermodynamic laws; equilibrium conditions) and say why they apply.
3. Solve symbolically first; check the dimensions of the symbolic answer.
4. Check limiting cases (zero mass, infinite time, small angles) and symmetry.
5. Substitute numbers last, with consistent SI units; keep significant figures honest.
6. Propagate uncertainty: for f(x, y), σ_f² ≈ (∂f/∂x)² σ_x² + (∂f/∂y)² σ_y² for independent errors.
7. Compare with an order-of-magnitude estimate and with known values.

## 9. Graph pattern for a proof

Definitions and hypotheses (facts or rules) → lemmas (claims with their own small subgraphs) → main steps (inference nodes with methods such as `deduction.modus_ponens`, `deduction.case_analysis`, `deduction.induction`, `deduction.reductio`, `deduction.algebra`, `deduction.computation`) → theorem (conclusion). Lemma dependencies are `depends_on` edges; a step that is plausible but unproved is a `gap` linked to the step it would complete. The checker rejects circular support, so a proof that uses its own conclusion shows up immediately.
