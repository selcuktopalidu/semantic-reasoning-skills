# Proofs as Dependency Graphs: A Skill for Rigorous Mathematical Proof and Scientific Problem Solving with Language Models

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-06 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Natural-language proofs written by language models fail in characteristic ways: a lemma used outside its hypotheses, a quantifier silently swapped, a division by a quantity that may vanish, a case forgotten, a step covered by "clearly". This report presents a skill that makes an assistant write a proof as a dependency graph of definitions, hypotheses, lemmas and steps, each step with its justification and with a stated reason for being taken. The strategy is chosen from the logical form of the goal, every cited theorem has its hypotheses checked, unproved steps appear as explicit gaps, and the result is verified by numerical and symbolic checks and, when available, by a proof assistant. For science problems the same graph carries model assumptions and the classical checks of units, dimensions, limiting cases, symmetry and conservation laws. Because a crisp proof graph evaluates exactly as classical logic would, its explanations are structural: which premises the result depends on, which objection a careful reader would raise and how it is answered, and which step would have to fail for the theorem to fall. The proof that √2 is irrational serves as a worked example.

**Keywords:** mathematical proof; natural deduction; proof strategies; problem solving; dimensional analysis; proof assistants; explainable AI; large language models

---

## 1. Introduction

Language models now solve many competition and textbook problems, and they are increasingly combined with symbolic tools: neural guidance with a symbolic deduction engine solved olympiad geometry problems without human demonstrations (Trinh et al., 2024), language models have been used to guide formal theorem proving (Polu & Sutskever, 2020), and supervising the individual steps of a solution, rather than only its final answer, improves the reliability of mathematical reasoning (Lightman et al., 2024). What these results share is attention to the step: a solution is trustworthy when each step can be checked.

The skill described here applies that lesson to informal proofs, the kind a student, a teacher or a referee reads. It asks the assistant to represent the proof as a semantic reasoning graph (Topal, 2026a) in which each step is a node with its premises, its rule of inference and its warrant, so that the proof can be checked step by step by a human and, for its structural properties, by a program.

## 2. A proof is a graph

Gentzen's (1935) natural deduction already presents a proof as a tree of inferences; sharing a lemma between several branches turns the tree into a directed acyclic graph. In the skill, definitions and hypotheses are leaves, lemmas are intermediate claims with their own sub-graphs, steps are inference nodes labelled with their rule (modus ponens, contraposition, case analysis, induction, reductio, algebraic manipulation, computation), and the theorem is the conclusion. Dependencies between lemmas are explicit edges. Two structural properties then become mechanically checkable: the graph contains no cycle of support, so the proof does not use its own conclusion, and every step has premises and a single conclusion, so no claim floats free.

In pure mathematics every proven node has value 1 and every unproved step is a gap node, not a node with a small probability. By the classical-collapse property of the framework's semantics, a crisp proof graph evaluates exactly as its Boolean reading would, so the numerical machinery stays silent where it should, and probabilities appear only for empirical inputs, measurements and steps checked numerically but not proved.

Lakatos (1976) described the growth of mathematical knowledge as a dialogue of proofs and refutations, in which counterexamples and objections force the hidden lemmas of a proof into the open. The graph gives this dialogue a place: an objection to a step is an undercutter of that step, and the proof is complete only when every objection has been answered by a lemma or a definition.

## 3. Why each step

A proof explains why its theorem holds only if the reader also understands why each step was taken. The skill therefore makes the choice of strategy part of the record. The plan is chosen from the logical form of the goal (Pólya, 1945; Velleman, 2006): an implication by assuming the antecedent, by contraposition or by contradiction; a universal statement by an arbitrary element or by induction; an existential statement by a construction or a non-constructive argument; a biconditional in both directions; a set equality by double inclusion; and characteristic tools for inequalities, counting, processes and existence. The `why` of each step records this choice in a sentence — "contraposition, because 'n odd ⇒ n² odd' is a one-line computation" — and that sentence is what a student needs in order to reproduce the argument rather than memorise it.

The skill also lists the classical failure points that a careful reader checks: quantifier order, empty, zero and boundary cases, division by possibly vanishing quantities, squaring both sides, interchanging limits, sums and integrals, circular use of the result, proving the converse, and steps asserted as obvious.

## 4. Verification

The skill prescribes a "look back" phase in Pólya's sense with three levels of check. Numerical and brute-force checks of small cases catch false statements early. Symbolic computation verifies identities and simplifications. For critical claims, formalisation in a proof assistant such as Lean 4 (de Moura & Ullrich, 2021) with its mathematical library (The mathlib Community, 2020) gives a certificate, with the caveat — which the skill makes explicit — that the formal statement may differ subtly from the informal one. A final check asks whether every hypothesis of the theorem was used; an unused hypothesis signals either an error or a stronger result.

## 5. Science problems

For problems in physics, chemistry and engineering the graph carries the model and its idealisations as assumption nodes (frictionless surfaces, ideal gases, small angles) and the governing principles as rules (conservation laws, Newton's laws, equilibrium conditions), each with a warrant for why it applies. The classical checks become steps of the graph: dimensional analysis of every equation, limiting and special cases, symmetry, an order-of-magnitude estimate before substitution, honest significant figures and propagated measurement uncertainty. For empirical hypotheses the skill turns to the causal reference of the collection: controls, confounders, replication, and the difference between statistical and practical significance.

## 6. A worked example

The goal ¬(√2 ∈ ℚ) has the form of a negation, so the plan is a reductio.

**Figure 1.** Proof graph, rendered from `examples/graphs/proof-and-problem-solving.json`.

<!-- BEGIN GENERATED: mermaid-proof-and-problem-solving -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is √2 irrational?"}
    D1[\"<b>D1</b> x is rational if x = p/q for<br/>integers p, q with q ≠ 0"\]
    R1[["<b>R1</b> Every rational number can be<br/>written as p/q in lowest terms,<br/>gcd(p, q) = 1"]]
    F1["<b>F1</b> For every integer k, (2k + 1)² =<br/>2(2k² + 2k) + 1, which is odd"]
    I0(("CP · v 1.00"))
    L1("<b>L1</b> For every integer n: if n² is<br/>even, then n is even<br/><i>v 1.00</i>")
    A1>"<b>A1</b> Suppose √2 = p/q with integers p,<br/>q, q ≠ 0 and gcd(p, q) = 1"]
    I1(("Alg · v 1.00"))
    K1("<b>K1</b> p² = 2q², so p² is even<br/><i>v 1.00</i>")
    I2(("MP · v 1.00"))
    K2("<b>K2</b> p is even: p = 2m for some integer<br/>m<br/><i>v 1.00</i>")
    I3(("MP · v 1.00"))
    K3("<b>K3</b> q is even<br/><i>v 1.00</i>")
    I4(("Def · v 1.00"))
    K4("<b>K4</b> 2 divides both p and q,<br/>contradicting gcd(p, q) = 1<br/><i>v 1.00</i>")
    X1[/"<b>X1</b> Why may p/q be taken in lowest<br/>terms?"\]
    I5(("RAA · v 1.00"))
    C1(["<b>C1</b> √2 is irrational<br/><i>v 1.00</i>"])
    F1 --> I0
    I0 ==> L1
    A1 --> I1
    I1 ==> K1
    K1 --> I2
    L1 --> I2
    I2 ==> K2
    K2 --> I3
    L1 --> I3
    I3 ==> K3
    K2 --> I4
    K3 --> I4
    A1 --> I4
    I4 ==> K4
    X1 -.->|undercuts| I4
    R1 -.->|attacks| X1
    K4 --> I5
    D1 --> I5
    I5 ==> C1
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
    class D1 definition
    class R1 rule
    class F1 fact
    class I0,I1,I2,I3,I4,I5 inference
    class L1,K1,K2,K3,K4 claim
    class A1 assumption
    class X1 objection
    class C1 conclusion
    linkStyle 14,15 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-proof-and-problem-solving -->

Assume √2 = p/q with integers p, q, q ≠ 0 and gcd(p, q) = 1. Squaring and clearing the denominator gives p² = 2q², a reversible step because q ≠ 0. The parity lemma — if n² is even then n is even — is proved separately by contraposition from the identity (2k + 1)² = 2(2k² + 2k) + 1, and applied twice: to p, which gives p = 2m, and after substitution (q² = 2m²) to q. Then 2 divides both p and q, contradicting the assumption that the fraction is in lowest terms, and the reductio discharges the assumption. The step a careful reader questions — why may the fraction be taken in lowest terms? — is in the graph as an objection, answered by the lemma that every rational number can be reduced by dividing numerator and denominator by their greatest common divisor.

The checker evaluates the theorem to 1, finds no circularity and no unsupported step, and labels the objection OUT. The explanations are structural, as they should be in mathematics. With definitions and the reduction lemma held as background, the attribution gives the theorem's support in equal shares to the algebraic identity behind the parity lemma and to the reductio hypothesis, which the derivation of the contradiction uses and the final step discharges. The counterfactual says the same thing in another way: the theorem would fall only if one of these essential premises failed. These are exactly the two places a referee would look first.

## 7. Limitations

The graph makes a proof easier to check; it does not certify it. An assistant can state a lemma wrongly, cite a theorem whose hypotheses it has not verified or formalise a statement other than the one intended, and the structural checker will not notice. Only formal verification gives a certificate, and only for the formal statement. The skill reduces these risks by requiring warrants and hypothesis checks and by recommending formal verification for critical claims, but it does not remove them. Evaluating whether proof graphs help students learn to prove, or help referees find errors faster, would require classroom and reviewing studies; autoformalisation of the graphs into Lean is a natural technical extension.

## 8. Conclusion

Writing a proof as a dependency graph with warrants changes little about the mathematics and a great deal about its accountability. Every step can be pointed at, every lemma's use can be traced, every objection has a place, and the explanation of why the theorem holds comes from the structure of the proof itself.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/proof-and-problem-solving`; worked example in `examples/proof-and-problem-solving.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

de Moura, L., & Ullrich, S. (2021). The Lean 4 theorem prover and programming language. In *Automated Deduction – CADE 28*, LNCS 12699 (pp. 625–635). Springer.

Gentzen, G. (1935). Untersuchungen über das logische Schließen. *Mathematische Zeitschrift, 39*, 176–210 and 405–431.

Lakatos, I. (1976). *Proofs and Refutations: The Logic of Mathematical Discovery*. Cambridge University Press.

Lightman, H., Kosaraju, V., Burda, Y., Edwards, H., Baker, B., Lee, T., Leike, J., Schulman, J., Sutskever, I., & Cobbe, K. (2024). Let's verify step by step. In *International Conference on Learning Representations (ICLR 2024)*.

Pólya, G. (1945). *How to Solve It*. Princeton University Press.

Polu, S., & Sutskever, I. (2020). Generative language modeling for automated theorem proving. arXiv:2009.03393.

The mathlib Community. (2020). The Lean mathematical library. In *Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020)* (pp. 367–381).

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Trinh, T. H., Wu, Y., Le, Q. V., He, H., & Luong, T. (2024). Solving olympiad geometry without human demonstrations. *Nature, 625*, 476–482.

Velleman, D. J. (2006). *How to Prove It: A Structured Approach* (2nd ed.). Cambridge University Press.

## How to cite

```bibtex
@techreport{topal2026proof,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Proofs as Dependency Graphs: A Skill for Rigorous Mathematical Proof and Scientific Problem Solving with Language Models},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-06},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
