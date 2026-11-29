# Evidence-Bound Code Audits: Contracts, Taint Paths and Argument Graphs for Explainable Software Review

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-08 · Version 1.0 · 29 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Automated code review lives or dies by trust. A reviewer that reports plausible but unfounded problems is soon ignored, and one that misses real defects is dangerous; language-model reviewers add the further risk of confident claims about code they have not traced. This report presents a code-audit skill that binds every finding to evidence in a semantic reasoning graph. The assistant maps the system and its trust boundaries, states the intended contracts of critical functions, follows untrusted data from sources to sinks, and records each finding as a claim concluded from quoted code at named locations and a violated rule, with a concrete failure scenario, a confidence level, a severity and a minimal fix. The strongest mitigation argument against each finding is part of the graph and must be answered, and confirmed findings come with a test that demonstrates the defect rather than an exploit. Explanations computed from the graph distinguish what reading established from what testing established and say which evidence carries the finding. A worked case on an SQL injection illustrates the method.

**Keywords:** code review; software security; static analysis; taint analysis; Hoare logic; CWE; argumentation; explainable AI; large language models

---

## 1. Introduction

Experience with static analysis in industry taught a lesson that applies with more force to language-model reviewers: developers act on findings they trust and ignore tools that cry wolf (Bessey et al., 2010). At the same time, assistants that write code have been shown to produce security weaknesses at a substantial rate (Pearce et al., 2022), so review is needed more, not less. The answer the skill gives is evidential discipline. A finding is not an opinion about code but an argument from the code: this value comes from here, reaches there unchanged, and there it breaks this rule, as this test shows.

The semantic reasoning graph of the framework report (Topal, 2026a) gives the argument a form in which its evidence, its rule, its weakest point and the counterargument it survived are all explicit.

## 2. Findings as arguments

Three classical ideas supply the content of the arguments. The first is the program contract: a precondition, a postcondition and invariants, in the tradition of Floyd (1967) and Hoare (1969). A correctness finding is a violated contract, and stating the contract first protects against "findings" that are merely unfamiliar behaviour. Loops are reviewed by their invariant and variant, and a loop whose invariant cannot be stated is a good place to look for a bug. The second is information flow: a security finding is usually a path along which untrusted data reaches a sensitive operation without the neutralisation that operation requires. Static taint analysis automates the search for such paths (Livshits & Lam, 2005); the skill asks the assistant to perform it by hand when no tool is available, recording sources, transformations and sinks as evidence nodes. The third is abstraction: sound static analysis rests on abstract interpretation (Cousot & Cousot, 1977), and the skill borrows its humility. Reading code establishes what a path permits, not what will happen in every deployment, which is why confirmation by a test is a separate and stronger line of evidence.

Findings are classified by the Common Weakness Enumeration and grouped by the OWASP Top 10:2025 categories; threats are enumerated with STRIDE over a data-flow diagram of the system (Shostack, 2014); severity combines impact and likelihood, as a graded judgment or, when a standard score is required, with CVSS v4.0 (FIRST, 2023).

## 3. The evidence discipline

Each finding in the graph rests on evidence nodes that name a location and quote the code. It states a failure scenario precise enough to test: this input produces this wrong behaviour. It records the mitigations that were looked for — framework auto-escaping, middleware that enforces authentication, parameterised queries elsewhere — as attacks on the finding; if one holds, the finding falls, and the graph shows why it did. Its confidence is one of three levels: confirmed (a test or a tool reproduces it), likely (the path is clear and the mitigations were ruled out by reading), or possible (the path depends on configuration or input that was not verified). Confirmed defects are demonstrated by a failing test — property-based testing (Claessen & Hughes, 2000) turns a contract into an executable check — and the fix comes with the test as a regression guard.

The skill is defensive. It explains impact, reproduction by test and repair; it does not write weaponised exploits or help attack systems the user does not own or is not authorised to test; it does not repeat secrets it finds but says where they are and that they must be rotated.

## 4. The skill

The method runs from scope and threat model through a map of components, entry points, data stores and trust boundaries, the contracts of critical functions, a correctness review (boundaries, null and empty inputs, overflow, floating point, time, encodings, error paths, resource cleanup, concurrency, idempotency), a security review by taint paths and access control, the evidence discipline above, the use of static analysers, dependency audits and tests as evidence to verify rather than as findings, and finally root cause and fix. Language-specific pitfalls, a CWE map and a finding template are in the skill's reference file.

## 5. A worked case: an SQL injection

The handler under review reads a query parameter, builds an SQL statement with an f-string and executes it:

```python
name = request.args.get("name", "")                           # line 12
query = f"SELECT id, email FROM users WHERE name = '{name}'"   # line 13
rows = db.execute(query).fetchall()                            # line 14
```

**Figure 1.** Reasoning graph of the audit, rendered from `examples/graphs/code-audit.json`.

<!-- BEGIN GENERATED: mermaid-code-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Is find_user safe against<br/>injection?"}
    N1["<b>N1</b> find_user, GET /users"]
    E1[/"<b>E1</b> app/users.py:12 reads name from<br/>the query string"/]
    E2[/"<b>E2</b> app/users.py:13 builds the SQL<br/>text with an f-string containing<br/>name"/]
    E3[/"<b>E3</b> app/users.py:14 executes the<br/>string as SQL"/]
    E4[/"<b>E4</b> Nothing between lines 12 and 14<br/>validates, escapes or<br/>parameterises name<br/><i>p 0.95</i>"/]
    R1[["<b>R1</b> Untrusted input placed into the<br/>text of an SQL statement lets the<br/>caller change its structure<br/>(CWE-89)"]]
    I1(("Sub · v 0.95"))
    K1("<b>K1</b> Untrusted input flows unchanged<br/>from line 12 into the SQL executed<br/>at line 14<br/><i>v 0.95</i>")
    I2(("MP · v 0.95"))
    E5[/"<b>E5</b> A unit test with name = x' OR<br/>'1'='1 returns every user instead<br/>of none"/]
    C1(["<b>C1</b> find_user is vulnerable to SQL<br/>injection (CWE-89); confirmed by<br/>test<br/><i>v 0.95</i>"])
    X1[/"<b>X1</b> The database driver may escape the<br/>value automatically<br/><i>μ 0.30</i>"\]
    E6[/"<b>E6</b> The driver escapes only bound<br/>parameters, execute(sql, params);<br/>here one pre-built string is<br/>passed<br/><i>p 0.95</i>"/]
    G1("<b>G1</b> ? Whether /users requires<br/>authentication; this sets the<br/>severity")
    T1[\"<b>T1</b> Use a parameterised query,<br/>db.execute(#quot;SELECT id, email<br/>FROM users WHERE name = ?#quot;,<br/>(name,)), and keep the test as a …"/]
    N1 -->|receives| E1
    E1 -->|flows to| E2
    E2 -->|flows to| E3
    E1 --> I1
    E2 --> I1
    E3 --> I1
    E4 --> I1
    I1 ==> K1
    K1 --> I2
    R1 --> I2
    I2 ==> C1
    E5 -->|supports| C1
    X1 -.->|attacks| C1
    E6 -.->|attacks| X1
    G1 -->|severity depends on| C1
    T1 -->|fixes| C1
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
    class N1 entity
    class E1,E2,E3,E4,E5,E6 evidence
    class R1 rule
    class I1,I2 inference
    class K1 claim
    class C1 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 12,13 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-code-audit -->

Three evidence nodes quote the source, the interpolation and the sink, and a fourth records that nothing between them validates, escapes or parameterises the value (confidence 0.95). The taint step is deductive because every statement on the path copies or interpolates the value and none neutralises it; the finding then follows from the definition of CWE-89 by modus ponens. A unit test with the input `x' OR '1'='1` returns every user, a second and independent line of support. The strongest mitigation argument — that the database driver might escape the value automatically (degree 0.3) — is answered by the fact that drivers escape bound parameters only, while this call passes a single pre-built string; it retains 0.05, and the finding is supported to 0.95 and labelled IN.

The explanations computed from the graph reflect the structure of the evidence. The attribution gives the confirming test the largest share (0.75), the fact that answers the mitigation argument a smaller positive share (0.09), the mitigation argument a negative share (−0.07), and each of the four reading-based evidence nodes 0.05. The counterfactual analysis finds that no single item of evidence, changed on its own, would overturn the finding, because reading and testing establish it independently. The severity remains open in the graph as a gap, since it depends on whether the endpoint requires authentication, and the fix — a parameterised query, with the test kept as a regression test — is attached as an action.

## 6. Discussion

The graph is a review artefact as much as a reasoning device. Posted alongside a pull request, it lets the author of the code see exactly which lines the finding rests on, which rule it invokes, which mitigation was considered and why it fails, and what test reproduces the problem. A disagreement then has a precise object: the author can contest a quoted line, the rule, the mitigation analysis or the test, rather than the reviewer's tone. The separation of reading-based and test-based evidence also gives a natural interpretation to the confidence levels, and the counterfactual identifies findings that rest on a single unverified premise, which are the ones most likely to be false positives.

## 7. Limitations

The skill reviews code by reading and, where possible, by running tools and tests; it is not a substitute for a professional security assessment, and its reading can be wrong in ways that a test would reveal. Tools produce false positives and false negatives of their own, which is why their output enters the graph as evidence to verify. Severity judgments depend on deployment facts that the code does not show. The effect of evidence-bound review on false-positive rates and on developers' acceptance of findings is an empirical question; benchmark suites with known vulnerabilities, such as the OWASP Benchmark project, and studies of review comments accepted by developers would be natural evaluations.

## 8. Conclusion

A code-review finding earns trust when it can be checked: quoted code, a violated rule, a failure scenario, the counterargument it survived and a test that reproduces it. Representing findings as arguments in a reasoning graph makes that the default, and explanations computed from the graph show which evidence the finding actually rests on.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/code-audit`; worked case in `examples/code-audit.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Bessey, A., Block, K., Chelf, B., Chou, A., Fulton, B., Hallem, S., Henri-Gros, C., Kamsky, A., McPeak, S., & Engler, D. (2010). A few billion lines of code later: Using static analysis to find bugs in the real world. *Communications of the ACM, 53*(2), 66–75.

Claessen, K., & Hughes, J. (2000). QuickCheck: A lightweight tool for random testing of Haskell programs. In *Proceedings of the Fifth ACM SIGPLAN International Conference on Functional Programming (ICFP 2000)* (pp. 268–279).

Cousot, P., & Cousot, R. (1977). Abstract interpretation: A unified lattice model for static analysis of programs by construction or approximation of fixpoints. In *Proceedings of the 4th ACM Symposium on Principles of Programming Languages (POPL 1977)* (pp. 238–252).

FIRST. (2023). *Common Vulnerability Scoring System v4.0: Specification Document*. Forum of Incident Response and Security Teams.

Floyd, R. W. (1967). Assigning meanings to programs. In *Mathematical Aspects of Computer Science, Proceedings of Symposia in Applied Mathematics, 19* (pp. 19–32). American Mathematical Society.

Hoare, C. A. R. (1969). An axiomatic basis for computer programming. *Communications of the ACM, 12*(10), 576–580.

Livshits, V. B., & Lam, M. S. (2005). Finding security vulnerabilities in Java applications with static analysis. In *Proceedings of the 14th USENIX Security Symposium*.

MITRE. *Common Weakness Enumeration (CWE)*. https://cwe.mitre.org

OWASP Foundation. (2025). *OWASP Top 10:2025*. https://owasp.org/Top10/

Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., & Karri, R. (2022). Asleep at the keyboard? Assessing the security of GitHub Copilot's code contributions. In *2022 IEEE Symposium on Security and Privacy (SP)* (pp. 754–768).

Shostack, A. (2014). *Threat Modeling: Designing for Security*. Wiley.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

## How to cite

```bibtex
@techreport{topal2026code,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Evidence-Bound Code Audits: Contracts, Taint Paths and Argument Graphs for Explainable Software Review},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-08},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
