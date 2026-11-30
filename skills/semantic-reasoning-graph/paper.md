# Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-01 · Version 1.2 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Language-model assistants are increasingly asked questions whose answers matter: whether a contract can be cancelled, what a test result means, whether a financial product is permissible, whether a photograph is genuine. They answer fluently, but fluency is not justification, and the reasoning they write out is known not always to reflect what drove the answer. This report proposes the *semantic reasoning graph* (SRG), a typed graph of an argument in which facts, rules, definitions, assumptions, hypotheses, inference steps, objections and conclusions are nodes, and premise, conclusion, support, attack, undercut, causal, evidential and provenance relations are edges. Each node carries separate grades for vagueness (a fuzzy truth degree) and uncertainty (a probability), and each step carries a reliability and a stated warrant. We give the graph a semantics based on t-norms and t-conorms, connect it to Bayesian updating for hypotheses and to a crisp labelling in the spirit of grounded argumentation semantics, and derive four kinds of explanation directly from it: the warrant of each step, Shapley attribution of the conclusion to its premises, contrast with the strongest rival, and the smallest counterfactual change that would overturn the conclusion. The approach is packaged as twenty-three open Agent Skills: general, legal, public-law, administrative-law, medical, financial, Islamic finance, proof, game and workflow audit, code audit and open-source intelligence reasoning; audits of tokenized real-world assets, stablecoins, wallets, tokenomics and Islamic smart contracts; and management skills for hospitals, universities, start-ups and bank personnel, for SWOT and persona analysis, and for selecting educational AI agents, with dependency-free tools to check, evaluate, explain and render graphs. We describe the design, state its basic properties, work through an example and report how the artefact was verified.

**Keywords:** explainable AI; argumentation; fuzzy logic; causal inference; large language models; agent skills; semantic graphs; counterfactual explanation

---

## 1. Introduction

When a person asks an assistant whether a ban on ice cream would reduce drownings, the correct answer is short — no — but the reason it is correct is not. The two series do rise and fall together; the inference from that correlation to a causal effect is a classic error; a common cause (hot weather) explains the pattern; and a ban is an intervention, whose effect depends on causal paths rather than on correlations. A good answer makes each of these moves visible, says which of them carries the weight, and says what would have to be different for the answer to change.

Current assistants can produce such an answer, but nothing obliges them to, and two problems make a written chain of reasoning insufficient by itself. The first is that it is hard to check: prose hides the structure of an argument, mixes several kinds of uncertainty, and lets a weak step pass between two strong ones. The second is faithfulness. Studies of chain-of-thought explanations have shown that models can produce plausible reasoning that does not reflect the factors that actually influenced their answers (Turpin et al., 2023; Lanham et al., 2023). An explanation that cannot be checked against anything is only another output.

The proposal of this report is modest in mechanism and strict in discipline. We ask the assistant to build, while it reasons, an explicit graph of the argument with a fixed vocabulary, and to answer only what the graph supports. The graph is not a claim about the model's internal computation; it is an external object that a reader, or a small program, can inspect. Once the argument exists in this form, the usual questions people ask about an explanation — how, why, why not, and what if (Miller, 2019) — have computable answers.

The contributions are as follows. Section 3 defines the semantic reasoning graph and its value annotations, keeping vagueness, uncertainty and the reliability of inference apart. Section 4 gives the graph a semantics and states some elementary properties. Section 5 derives four explanation types from the semantics. Section 6 describes how the method is packaged as portable Agent Skills, and Section 7 works through an example. Section 8 reports how the artefact was verified, Section 9 relates the work to existing research, and Section 10 discusses its limits.

## 2. What an explanation has to do

The literature on explanation, in philosophy and in explainable AI, converges on a few requirements. Explanations are contrastive: people ask why P rather than Q, and an answer that does not address the foil is felt to be incomplete (Lipton, 1990; Miller, 2019). Explanations are selective: they cite the few causes that made the difference rather than every condition. They are often counterfactual: they say what minimal change would have produced a different outcome (Wachter et al., 2018). And for decisions with consequences, they must be checkable, which argues for interpretable structure over post-hoc rationalisation (Rudin, 2019).

A reasoning graph meets these requirements if it records, besides the conclusion, the alternatives that were considered, the relative contribution of the premises, and enough quantitative information to compute what would change the outcome. It must also separate kinds of doubt that prose runs together. "The delay was unreasonable" may be partly true even when every fact about the delay is known: this is vagueness, the province of fuzzy logic (Zadeh, 1965, 1975). "The parcel arrived on 12 May" is either true or false, and our doubt about it is uncertainty, the province of probability. A step such as an analogy or an inference to the best explanation may be weak even when its premises are certain. The graph therefore keeps three separate numbers: truth, confidence and strength.

## 3. The semantic reasoning graph

**Definition 1.** A semantic reasoning graph is a tuple G = (N, E, τ, t, c, s, w) where N is a finite set of nodes; τ : N → 𝒯 assigns each node a type from 𝒯 = {question, fact, evidence, definition, rule, assumption, hypothesis, claim, inference, objection, conclusion, gap, entity, action, source}; E is a finite set of typed edges (x, y, ℓ) with x, y ∈ N and ℓ drawn from a fixed set of edge types; t and c are partial maps N → [0, 1] giving the fuzzy truth degree and the probability of a node; s is a partial map from inference nodes to [0, 1] giving the strength of the step; and w is a partial map from edges to [0, 1] giving their weight.

The node types fall into four groups. *Propositional* nodes (fact, evidence, definition, rule, assumption, hypothesis, claim, objection, conclusion) state something that can be more or less established. *Inference* nodes reify a single reasoning step, so that the step itself can be inspected and attacked; each carries a method (deduction by modus ponens, subsumption, reductio; defeasible application of a rule; analogy; abduction; induction; Bayesian or causal inference; fuzzy rule application; decision) and a `why`, a sentence stating the warrant for using that method here. *Semantic* nodes (entity, source) anchor the argument in the world, and *procedural* nodes (question, gap, action) record what is asked, what is missing and what should be done.

The edge types are equally few. A premise edge enters an inference node and a concludes edge leaves it; a supports edge is shorthand for a one-premise step. Attacks follow the distinctions of structured argumentation (Pollock, 1987; Modgil & Prakken, 2014): an attack on a claim rebuts it, an attack on a premise undermines it, and an undercut attacks the step itself — the natural home of exceptions and of broken warrants. Causal edges distinguish asserted causal influence from mere correlation. Evidential edges carry a likelihood ratio, or a likelihood under each hypothesis of a group. Provenance edges record that one item was derived from another, which matters whenever independence of evidence is at stake. Finally, the graph may carry formal renderings of nodes (propositional, first-order, deontic, temporal) as annotations, so that a reader can check a translation as well as an inference.

The **base value** of a propositional node is b(n) = t(n) · c(n), with a missing component read as 1 and a node marked rejected read as 0. The product has a simple reading: if a crisp fact holds with probability c and, when it holds, a vague predicate applies to degree t, the expected degree of truth is c · t.

## 4. Evaluating a graph

Fix a t-norm T, a t-conorm S and the standard negation N(x) = 1 − x (Klement et al., 2000; Hájek, 1998). For an inference node I with premises P(I), undercutters U(I) and strength s(I), and for a propositional node n with concluding steps and supporters Σ(n) and attackers A(n), define

  v(I) = T( T_{p ∈ P(I)} v(p), s(I) ) ⊗ N( S_{u ∈ U(I)} T(v(u), w_u) ),
  v(n) = T( S_{σ ∈ Σ(n)} v(σ), N( S_{a ∈ A(n)} T(v(a), w_a) ) ),

where ⊗ is T, the support term of a node without supporters is its base value, and an empty T is 1 and an empty S is 0. When the support relation is acyclic, which the checker requires (a cycle of support is circular reasoning), and attacks introduce no cycle, the definition is a recursion over a topological order and v is unique.

**Proposition 1 (monotonicity).** In an acyclic graph, let ℓ be a leaf and n a node reachable from ℓ. If every path from ℓ to n contains an even number of attack or undercut edges, v(n) is non-decreasing in the base value of ℓ; if every such path contains an odd number, v(n) is non-increasing in it.

*Proof sketch.* T and S are non-decreasing in each argument and N is non-increasing. Unfolding the recursion, v(n) is a composition of these operations in which ℓ occurs, along each path, under as many negations as the path has attack or undercut edges; if all these counts have the same parity, the composition is monotone in the corresponding direction. ∎

**Proposition 2 (weakest link).** With T = min, the value of a conclusion reached through a single chain of steps is at most the smallest base value among the premises of the chain and the smallest strength among its steps.

**Proposition 3 (classical collapse).** If every base value, strength and weight lies in {0, 1}, then for any choice of T and S the value of every node equals the truth value of the Boolean formula obtained by reading premises as conjunction, alternative supports as disjunction and attacks as conjunction with a negation.

Propositions 2 and 3 are immediate from the boundary conditions of t-norms and t-conorms. Proposition 2 is the formal content of the familiar principle that an argument is as strong as its weakest link (Pollock), and Proposition 3 says that crisp mathematics comes out exactly as classical logic would have it; the proof example in this collection evaluates to 1 for that reason.

With T = min and S = max a single best line of support decides and independent supports do not accrue; the probabilistic sum S(a, b) = a + b − ab lets independent arguments accrue and is available when the supports are in fact independent. Running the evaluation under several t-norms is itself a robustness check: a conclusion that holds under min but fails under the product is fragile in a way worth reporting.

**Cycles of attack.** Mutual attack is common (two readings of a clause, two rival experts). When attacks form a cycle, the checker computes a fixed point of the update map F by averaged iteration x_{k+1} = ½ x_k + ½ F(x_k). With T = min and S = max every coordinate of F is a composition of min, max and 1 − x, so F is non-expansive in the supremum norm, and averaged iteration of a non-expansive self-map of a compact convex set converges to a fixed point (Ishikawa, 1976). A symmetric pair of equally strong attacks converges to ½, which we read as undecided. For other t-norms F need not be non-expansive and the checker reports when the iteration fails to converge.

**Bayesian channel.** A hypothesis with a prior and evidence edges is updated in odds form, O(H | E₁, …, E_k) = O(H) · ∏ LR(E_i), or, for a group of mutually exclusive and exhaustive hypotheses with likelihoods, by normalising prior × ∏ P(E_i | H). When an evidence node itself is uncertain with probability c, its likelihood is tempered to L^c, a heuristic that shrinks unreliable evidence toward no information. The posterior becomes the hypothesis's base value inside the argument, so that probabilistic and argumentative reasoning meet in one graph without being confused. The checker reminds the reader that multiplying likelihood ratios assumes conditional independence.

**Crisp labelling.** Fuzzy values say how strong an argument is; they do not say whether an objection was ever answered. The checker therefore also computes a labelling L : N → {IN, OUT, UNDEC} as the least fixed point of three rules: a leaf is IN when all its attackers are OUT and OUT when one of them is IN; a step is IN when its premises are IN and its undercutters OUT, and OUT when a premise is OUT or an undercutter IN; a derived claim is IN when one supporter is IN and its attackers are OUT, and OUT when an attacker is IN or every supporter is OUT. On a graph made only of attacks this is the grounded labelling of Dung (1995) in Caminada's (2006) formulation. A conclusion that remains OUT or UNDEC is reported: some objection, however weak in degree, was left unanswered, and the assistant must answer it, reject it for a stated reason, or weaken the conclusion. Fuzzy evaluation and crisp labelling thus answer different questions — how strong, and is anything still open — and the answer reports both when they disagree.

## 5. Explanations computed from the graph

Let c be a conclusion and let Π be the set of *players*: the propositional leaves that the explanation varies, namely facts, evidence, assumptions, objections and uncertain rules, while rules and definitions held as certain background knowledge are fixed and hypotheses whose value comes from evidence are represented by their evidence. Write a_p for the actual value of player p.

**Warrant.** Every inference node carries a `why`. A reader who disagrees with an answer should be able to point at a single step and its stated warrant, and say which one fails. This is the explanation of *why this step*, and it is the part that no amount of numerical analysis can supply; the skills require it for every step and the checker warns when it is missing.

**Attribution.** For a coalition S ⊆ Π let ν(S) be the value of c when the players in S keep their actual values and the others are set to 0, "not established". The Shapley value (Shapley, 1953) of p,

  φ_p = Σ_{S ⊆ Π∖{p}} |S|! (|Π| − |S| − 1)! / |Π|! · [ ν(S ∪ {p}) − ν(S) ],

distributes ν(Π) − ν(∅) among the players and is the unique distribution that is efficient, symmetric, additive and gives nothing to null players. The analogy with feature attribution in machine learning (Lundberg & Lee, 2017) is deliberate, but here the "model" is the argument itself and the attribution has a direct reading: how much of the conclusion's support each premise carries. Under T = min a single chain with essential premises E yields ν(S) = ν(Π) · 1[E ⊆ S], a scaled unanimity game, and every essential premise receives ν(Π)/|E|; a premise that alone carries one of two independent lines receives more than premises that share a line; objections receive negative values. The computation is exact up to ten players and uses a fixed set of random permutations beyond that.

**Contrast.** The foils of c are the attackers of c and of the steps behind it, the rival hypotheses grouped with a hypothesis behind it, and the nodes it contradicts. For each foil the explanation states what defeats it: a counter-argument, the base rate, the ratio of likelihoods between the two hypotheses for each item of evidence, a rejection with reasons.

**Counterfactual.** For each player p, holding the others at their actual values, let f_p(x) be the value of c when p takes value x. When all paths from p to c have the same parity of attacks — the case in every graph of this collection — f_p is monotone by Proposition 1, so the point x*_p at which f_p crosses the acceptance threshold (0.5 by default) can be found by bisection, and |x*_p − a_p| is the smallest change in p alone that would overturn (or establish) c; with mixed parities the bisection still finds a crossing point, though not necessarily the nearest one. Sorting players by this quantity yields the most fragile premise. For a hypothesis in odds form the threshold prior has a closed form: the posterior equals 0.5 exactly when the prior odds equal the inverse of the product of the tempered likelihood ratios. When no single player can flip the conclusion, the explanation says so; this is the signature of independent lines of support.

These computations cost one evaluation, linear in the size of the graph, per coalition or bisection step: at most 2^10 evaluations for exact attribution and a few dozen per player for counterfactuals, which is negligible for graphs of the size people read.

## 6. From graph to skill

An Agent Skill is a folder with a `SKILL.md` file — a name, a description that tells the host assistant when to use it, and instructions — plus optional reference files and scripts that the assistant reads or runs only when needed (Agent Skills, 2025). The format is supported by many assistants and coding agents, which makes it a practical vehicle for a reasoning discipline rather than for a single product.

Each of the twenty-three skills has the same core. It instructs the assistant to frame the question, extract propositions faithfully from the text, formalise what carries weight, choose the mode of each step deliberately, build the graph, stress-test it, and conclude no more strongly than the graph allows. Every answer then has three parts: the answer with a calibrated confidence, the graph as a Mermaid diagram (and as JSON when the user wants machine-readable output or code can be run), and an account of how and why the conclusion was reached, including the contrast and the counterfactual. Seven rigour rules are shared by all skills, among them one proposition per node, a stated warrant for every step, the separation of vagueness from uncertainty, causal treatment of causal questions, arithmetic in code, a ban on invented sources and citations, and the obligation to state and answer the strongest objection.

The domain skills add a method, a vocabulary of node roles and a reference file: norm elements, subsumption and administrative-law review for law, with separate skills for proportionality and balancing in public law and for the five elements of an administrative act, its remedies and computed deadlines; differential diagnosis, likelihood ratios and GRADE for medicine; identities, accruals and valuation for finance; contract conditions, riba, gharar and qiyas for Islamic finance; strategies by the logical form of the goal for proofs; an explicit-state model checker for games and workflows; contracts and taint paths for code; source grading and Analysis of Competing Hypotheses for open-source intelligence; and, for five blockchain audits, a shared reference on smart-contract security together with the links between on-chain controls and off-chain rights for tokenized assets, reserve arithmetic and model-checked issuance for stablecoins, the signing pipeline for wallets, supply arithmetic and graded judgements for tokenomics, and the mapping from nominate contracts to code for Islamic smart contracts; and, for seven management skills, a shared reference on evidence, measures and gaming, causal evaluation, queues and decision analysis, together with ward queues for hospitals, indicators and incentives for universities, unit economics for start-ups, remuneration rules and conduct risk for banks, the classification test and TOWS pairing for SWOT analysis, fuzzy clustering and coverage for personas, and gates, analogies to published trials and pilots for educational AI agents. A build script copies the shared files into every skill, validates each skill against the specification, renders the examples, and produces a portable version of each skill — instructions of at most 8,000 characters and a single knowledge file — for assistants without skill support.

## 7. An illustration

The general skill's worked example asks whether a city should ban ice cream because ice cream sales and drownings are correlated (Figure 1). The case for the ban is an inductive step from co-movement to causation, of strength 0.4, undercut by the objection that correlation alone does not establish causation when a common cause is available. The rival explanation is an abduction of strength 0.85 from the correlation, the seasonal timing and a mechanism (hot weather raises both ice cream consumption and swimming) held with confidence 0.9. The policy question is then treated as an intervention: with no directed path from ice cream to drowning, intervening on ice cream leaves drowning unchanged.

**Figure 1.** Reasoning graph of the example, rendered by the checker from the JSON graph.

<!-- BEGIN GENERATED: mermaid-semantic-reasoning-graph -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Should the city ban ice cream to<br/>reduce drownings?"}
    E1[/"<b>E1</b> Monthly ice cream sales and<br/>drownings are strongly correlated<br/><i>p 0.95</i>"/]
    F1["<b>F1</b> Both series peak in the hottest<br/>months<br/><i>p 0.95</i>"]
    R1[["<b>R1</b> Hot weather raises both ice cream<br/>consumption and time spent<br/>swimming; more swimming means more<br/>drownings<br/><i>p 0.90</i>"]]
    I0(("Gen · s 0.40 · v 0.10"))
    K0("<b>K0</b> Eating ice cream causes drownings<br/><i>v 0.10</i>")
    X1[/"<b>X1</b> A correlation alone does not show<br/>causation when a common cause is<br/>available (cum hoc ergo propter<br/>hoc)<br/><i>μ 0.90</i>"\]
    I1(("IBE · s 0.85 · v 0.85"))
    K1("<b>K1</b> The correlation is produced by a<br/>common cause, hot weather<br/><i>v 0.85</i>")
    R2[["<b>R2</b> An intervention on X changes Y<br/>only through directed causal paths<br/>from X to Y"]]
    I2(("do() · s 0.90 · v 0.85"))
    C1(["<b>C1</b> No: a ban on ice cream would not<br/>reduce drownings<br/><i>v 0.85</i>"])
    T1[\"<b>T1</b> Act on the causal path instead:<br/>lifeguards, water-safety campaigns<br/>and warnings on hot days"/]
    V1["<b>V1</b> Hot weather"]
    V2["<b>V2</b> Ice cream consumption"]
    V3["<b>V3</b> Swimming exposure"]
    V4["<b>V4</b> Drownings"]
    E1 --> I0
    I0 ==> K0
    X1 -.->|undercuts| I0
    E1 --> I1
    F1 --> I1
    R1 --> I1
    I1 ==> K1
    K1 -.->|attacks| K0
    K1 --> I2
    R2 --> I2
    I2 ==> C1
    K0 -.->|attacks| C1
    T1 -->|instead| C1
    C1 -.->|answers| Q1
    V1 -->|causes| V2
    V1 -->|causes| V3
    V3 -->|causes| V4
    V2 -.-|correlates| V4
    K1 -->|names the common cause| V1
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
    class E1 evidence
    class F1 fact
    class R1,R2 rule
    class I0,I1,I2 inference
    class K0,K1 claim
    class X1 objection
    class C1 conclusion
    class T1 action
    class V1,V2,V3,V4 entity
    linkStyle 2,7,11 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-semantic-reasoning-graph -->

Under the default semantics the inductive step drops to 0.10, the causal claim behind the ban to 0.10, and the conclusion that a ban would not help is supported to degree 0.85, limited by the strength of the abduction; the crisp labelling puts the conclusion IN and the claim behind the ban OUT. The attribution divides the support equally (0.28 each) among the correlation, the timing and the mechanism — the causal rule is held fixed as background — which is what a single weakest-link chain should produce. The counterfactual analysis identifies the mechanism as the most fragile premise: lowering its confidence from 0.9 to below 0.5 would overturn the conclusion, a smaller change than for any other premise, which tells the reader where additional data (swimming numbers by month) would be most valuable. The checker also flags hot weather as a common cause of the correlated pair; the graph acknowledges the warning, since the confounder is exactly what the analysis is about.

## 8. How the artefact was verified

The tools are covered by unit tests of the evaluation semantics (t-norm variants, attack and undercut, accrual, attack cycles converging to ½, the crisp labelling, rejected nodes), the Bayesian channel (odds and group modes, over-claiming), the reasoning checks (circularity, over-claiming, confounders, mediators, colliders, evidence sharing an origin, accepted contradictions), the explanations (Shapley efficiency and the unanimity case, agreement of sampled and exact attribution, counterfactual thresholds, threshold priors, contrast), the renderers and the command line, together with tests of the model checker on soft-locks, deadlocks, unreachable states, dead transitions, invariants, bounds, ambiguity and the soundness of workflow nets. The test suite passes, and continuous integration runs it under Python 3.11 and 3.14 on every push. Every skill passes the reference validator of the Agent Skills specification; every example graph passes the checker without warnings (one warning is explicitly acknowledged, as described above); and every Mermaid diagram in the repository is parsed by the Mermaid library during development. The scripts use only the Python standard library.

These checks establish that the artefact does what it specifies. They do not establish that assistants equipped with the skills reason better than assistants without them; that is an empirical question addressed in Section 10.

## 9. Related work

Prompting strategies such as chain of thought (Wei et al., 2022), tree of thoughts (Yao et al., 2023) and graph of thoughts (Besta et al., 2024) organise the *search* for an answer as a sequence, tree or graph of intermediate thoughts. The semantic reasoning graph organises the *justification* of an answer: its nodes are propositions and steps with types and grades, and its edges are logical, dialectical, causal and evidential relations with a semantics. The two are complementary; a graph of thoughts could produce a semantic reasoning graph as its output.

The dialectical part of the graph follows abstract and structured argumentation (Dung, 1995; Prakken, 2010; Modgil & Prakken, 2014), the layout of arguments of Toulmin (1958) and the argumentation schemes of Walton et al. (2008), whose critical questions the skills use as a source of objections. Assigning degrees to arguments relates the evaluation to gradual semantics for bipolar argumentation frameworks (Cayrol & Lagasquie-Schiex, 2005; Baroni et al., 2019). The graded part draws on fuzzy logic and its t-norm based semantics (Zadeh, 1965; Hájek, 1998; Klement et al., 2000), the causal part on structural causal models (Pearl, 2009), and the semantic layer on knowledge graphs (Hogan et al., 2021). The explanation layer adapts Shapley attribution (Shapley, 1953; Lundberg & Lee, 2017), counterfactual explanation (Wachter et al., 2018) and contrastive explanation (Lipton, 1990; Miller, 2019) from explaining models to explaining arguments. Concerns about the faithfulness of model-generated reasoning (Turpin et al., 2023; Lanham et al., 2023) and the case for interpretable structure in high-stakes settings (Rudin, 2019) motivate the design.

## 10. Limitations

The graph is a reconstruction. Nothing in the method guarantees that it captures what drove a model's output; what it guarantees is that the stated argument can be checked and that the answer is constrained to be consistent with it. Whether this constraint improves the accuracy of answers, and whether people judge graph-based explanations more useful than prose, are empirical questions this report does not answer. A natural evaluation would compare assistants with and without the skills on domain benchmarks with known answers, measure calibration as well as accuracy, and ask domain experts to locate errors in graph-based and prose explanations of the same answers.

The numbers are judgments. Degrees of truth, probabilities, strengths and likelihoods are supplied by the assistant, and a graph with poorly chosen numbers can be internally consistent and still wrong. The method mitigates this by making each number visible, by deriving degrees from stated membership functions where possible, and by sensitivity and counterfactual analysis, but it cannot remove it. The choice of reference value in the attribution (a premise "not established" has value 0) is a modelling decision; other references give other, equally well-defined attributions. The tempered likelihood used for uncertain evidence is a heuristic.

Finally, the skills operate within the boundaries of their domains. They provide analysis, not legal, medical, financial or religious rulings, and they instruct the assistant never to invent sources and to mark what it could not verify.

## 11. Conclusion

Asking an assistant to reason inside an explicit, typed and graded graph changes what its explanations are. They stop being a second performance alongside the answer and become a description of an object that exists independently of the answer and can be checked. Because the object has a semantics, the standard forms of explanation — warrant, attribution, contrast and counterfactual — can be computed rather than improvised. The twenty-three skills released with this report apply the method across domains in which these properties matter most; their value in practice is now a matter for empirical study, for which the open format and tools are intended as a common ground.

---

**Availability.** Skills, tools, examples and papers: <https://github.com/selcuktopalidu/semantic-reasoning-skills> (MIT License). This paper's example: `examples/semantic-reasoning-graph.md` and `examples/graphs/semantic-reasoning-graph.json`.

**Declaration of generative AI use.** The skills, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Agent Skills. (2025). *Agent Skills specification*. https://agentskills.io

Baroni, P., Rago, A., & Toni, F. (2019). From fine-grained properties to broad principles for gradual argumentation: A principled spectrum. *International Journal of Approximate Reasoning, 105*, 252–286.

Besta, M., Blach, N., Kubicek, A., Gerstenberger, R., Podstawski, M., Gianinazzi, L., Gajda, J., Lehmann, T., Niewiadomski, H., Nyczyk, P., & Hoefler, T. (2024). Graph of thoughts: Solving elaborate problems with large language models. *Proceedings of the AAAI Conference on Artificial Intelligence, 38*.

Caminada, M. (2006). On the issue of reinstatement in argumentation. In *Logics in Artificial Intelligence (JELIA 2006)*, LNCS 4160 (pp. 111–123). Springer.

Cayrol, C., & Lagasquie-Schiex, M.-C. (2005). On the acceptability of arguments in bipolar argumentation frameworks. In *Symbolic and Quantitative Approaches to Reasoning with Uncertainty (ECSQARU 2005)*, LNCS 3571 (pp. 378–389). Springer.

Dung, P. M. (1995). On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games. *Artificial Intelligence, 77*(2), 321–357.

Hájek, P. (1998). *Metamathematics of Fuzzy Logic*. Kluwer.

Hogan, A., Blomqvist, E., Cochez, M., et al. (2021). Knowledge graphs. *ACM Computing Surveys, 54*(4), 1–37.

Ishikawa, S. (1976). Fixed points and iteration of a nonexpansive mapping in a Banach space. *Proceedings of the American Mathematical Society, 59*(1), 65–71.

Klement, E. P., Mesiar, R., & Pap, E. (2000). *Triangular Norms*. Kluwer.

Lanham, T., et al. (2023). Measuring faithfulness in chain-of-thought reasoning. arXiv:2307.13702.

Lipton, P. (1990). Contrastive explanation. *Royal Institute of Philosophy Supplements, 27*, 247–266.

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. In *Advances in Neural Information Processing Systems 30*.

Miller, T. (2019). Explanation in artificial intelligence: Insights from the social sciences. *Artificial Intelligence, 267*, 1–38.

Modgil, S., & Prakken, H. (2014). The ASPIC+ framework for structured argumentation: A tutorial. *Argument & Computation, 5*(1), 31–62.

Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.

Pollock, J. L. (1987). Defeasible reasoning. *Cognitive Science, 11*(4), 481–518.

Prakken, H. (2010). An abstract framework for argumentation with structured arguments. *Argument & Computation, 1*(2), 93–124.

Rudin, C. (2019). Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. *Nature Machine Intelligence, 1*(5), 206–215.

Shapley, L. S. (1953). A value for n-person games. In H. W. Kuhn & A. W. Tucker (Eds.), *Contributions to the Theory of Games II* (pp. 307–317). Princeton University Press.

Toulmin, S. E. (1958). *The Uses of Argument*. Cambridge University Press.

Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023). Language models don't always say what they think: Unfaithful explanations in chain-of-thought prompting. In *Advances in Neural Information Processing Systems 36*.

Wachter, S., Mittelstadt, B., & Russell, C. (2018). Counterfactual explanations without opening the black box: Automated decisions and the GDPR. *Harvard Journal of Law & Technology, 31*(2), 841–887.

Walton, D., Reed, C., & Macagno, F. (2008). *Argumentation Schemes*. Cambridge University Press.

Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., & Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. In *Advances in Neural Information Processing Systems 35*.

Yao, S., Yu, D., Zhao, J., Shafran, I., Griffiths, T. L., Cao, Y., & Narasimhan, K. (2023). Tree of thoughts: Deliberate problem solving with large language models. In *Advances in Neural Information Processing Systems 36*.

Zadeh, L. A. (1965). Fuzzy sets. *Information and Control, 8*(3), 338–353.

Zadeh, L. A. (1975). The concept of a linguistic variable and its application to approximate reasoning—I. *Information Sciences, 8*(3), 199–249.

## How to cite

```bibtex
@techreport{topal2026srg,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-01},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
