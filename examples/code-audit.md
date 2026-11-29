# Example: an injection check of `find_user`

Skill: `code-audit` · Graph: [graphs/code-audit.json](graphs/code-audit.json)

## Question

Is this handler safe against injection?

```python
# app/users.py
@app.route("/users")
def find_user():
    name = request.args.get("name", "")                           # line 12
    query = f"SELECT id, email FROM users WHERE name = '{name}'"   # line 13
    rows = db.execute(query).fetchall()                            # line 14
    return jsonify([dict(r) for r in rows])
```

## Answer

No. The `name` parameter flows unchanged from the query string (line 12) into the text of an SQL statement (line 13) that is executed as is (line 14), so a caller can change the statement's structure: SQL injection, CWE-89. A unit test with `name = x' OR '1'='1` returns every user, which confirms it. The fix is a parameterised query, `db.execute("SELECT id, email FROM users WHERE name = ?", (name,))`, with the test kept as a regression test. The severity depends on whether `/users` requires authentication.

## Reasoning graph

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

<!-- BEGIN GENERATED: check-code-audit -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: find_user is vulnerable to SQL injection (CWE-89); confirmed by test | 0.95 | IN |
<!-- END GENERATED: check-code-audit -->

## How and why

The finding is built from quoted code, not from a pattern match. The three evidence nodes are the source, the interpolation and the sink, and the taint step is deductive because every statement on the path either copies or interpolates the value and none neutralises it. The rule it breaks (R1) is the definition of CWE-89, so the finding follows by modus ponens.

An auditor's main risk is a false positive, so the strongest mitigation argument is put into the graph and tested: perhaps the driver escapes values automatically (X1). It does not here, because drivers escape bound parameters only and this call passes one pre-built string (E6). The confirming test carries most of the conclusion's weight, which is as it should be: reading establishes the path, the test establishes the behaviour.

<!-- BEGIN GENERATED: xai-code-audit -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.95, against 0.00 with no premise established; Shapley values):
  - E5 +0.75 — A unit test with name = x' OR '1'='1 returns every user instead of none
  - E6 +0.09 — The driver escapes only bound parameters, execute(sql, params); here one pre-built string is passed
  - X1 -0.07 — The database driver may escape the value automatically
  - E1 +0.05 — app/users.py:12 reads name from the query string
  - E2 +0.05 — app/users.py:13 builds the SQL text with an f-string containing name
  - E3 +0.05 — app/users.py:14 executes the string as SQL
  - E4 +0.05 — Nothing between lines 12 and 14 validates, escapes or parameterises name

**Why this conclusion and not the alternative (contrast).**
- C1 (0.95) rather than objection X1 (0.05) against C1: it is answered by E6.

**Smallest change that would flip it (counterfactual).**
- No single premise, changed on its own, would overturn C1: it rests on independent lines of support or on background rules only.
<!-- END GENERATED: xai-code-audit -->
