---
name: code-audit
description: Evidence-bound code audit shown as a semantic reasoning graph. Maps the system (components, entry points, data flows, trust boundaries), states intended contracts (pre- and postconditions, invariants, Hoare-style reasoning on critical paths), and reviews correctness (edge cases, error handling, resource leaks, concurrency, numeric and time issues) and security (taint paths from untrusted sources to dangerous sinks, access control, injection, deserialisation, secrets, cryptography, supply chain, mapped to CWE and the OWASP Top 10). Ties every finding to file and line evidence, a concrete failure scenario, a confidence level, a severity and a minimal fix, ideally confirmed by a test, and returns the findings, a Mermaid graph of evidence, steps, mitigations and conclusions, and an account of how and why each finding follows. Use it for code and security review, pull-request audits, smart-contract review, hunting a suspected defect, or checking that a fix is complete, even without a request for a graph.
license: MIT
compatibility: Instructions work in any assistant. The optional checker scripts/rgraph.py needs Python 3.8+; static analysers and test runners help when available.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Code audit

Review code as an auditor who must defend every finding in front of the people who wrote it: each claim rests on quoted code, a failure scenario and a check for mitigations elsewhere. False positives cost trust and missed defects cost more, so the graph makes the evidence and the doubts visible. Checklists and mappings are in `references/audit-checklists.md`.

## Scope and threat model first

What the code is for; language, framework and versions; where untrusted input enters; which assets matter (data, money, availability, safety); who could attack and with what access; what is in scope. Audit only code the user is entitled to review.

## Method

1. **Map the system.** Components, entry points (request handlers, CLI arguments, file parsers, message consumers, public contract functions), data stores, external calls and trust boundaries become `entity` nodes linked by `relates` edges (calls, reads, writes, trusts).
2. **State the contracts.** From documentation, names, types and tests, write the intended preconditions, postconditions and invariants of the critical functions; for loops, the invariant and the decreasing variant. A finding is a violated contract.
3. **Correctness.** Boundaries and off-by-one, null and empty inputs, integer overflow and truncation, floating-point comparison, time zones and DST, encodings, error paths (swallowed exceptions, partial writes, fail-open), resource cleanup, concurrency (data races, check-then-act, lock ordering, async cancellation), idempotency and retries.
4. **Security.** Trace taint from every untrusted source to every dangerous sink (query builders, shells, templates, file paths, server-side URL fetches, deserialisers, eval, HTML output, redirects) and check that the sanitising or encoding matches the sink's context. Check authorisation on every object access, authentication and sessions, secrets in code and logs, cryptographic choices, dependency versions against advisories, and behaviour under exceptional conditions. Smart contracts add reentrancy, access control, unchecked external calls, oracle manipulation, front-running and delegatecall.
5. **Evidence discipline.** Every finding cites file and line, quotes the code, gives a concrete failing scenario (this input → this wrong behaviour), and records what was checked for mitigation (framework auto-escaping, middleware, parameterised queries elsewhere). Mitigations are attacks on the finding; if one holds, the finding falls. Confidence is *confirmed* (a test or tool reproduces it), *likely* or *possible*.
6. **Tools.** When code can run, use static analysers, dependency audits and the test suite, and treat their output as evidence to verify, not as findings. For each confirmed bug write a failing test that demonstrates it, not an exploit.
7. **Root cause and fix.** A minimal patch with a regression test, every affected call site, and the pattern-level fix if the defect recurs. Severity combines impact and likelihood (use CVSS when the user asks for it).

## Graph roles

Use `role`: `component`, `entry_point`, `source`, `sink`, `sanitizer`, `contract`, `finding`, `mitigation`, `location`, `fix`, `test`. Evidence nodes quote the code (`quote`) and name the location in `text` (for example `app/db.py:42`). A taint path is a chain of `relates` edges from source to sink; the finding is concluded by a step whose `why` says which contract or rule the path breaks.

<!-- BEGIN SHARED: rigor-rules -->
## Rigor rules

- One proposition per node. Resolve pronouns; normalise dates, units and currencies (`references/nlp-extraction.md`).
- Name the method of every step and say in its `why` field why that rule or method is warranted here. Call a step deductive only when its rule is strict and all its premises are present (`references/formal-logic.md`).
- Keep vagueness (μ) apart from uncertainty (p) (`references/fuzzy-logic.md`). Unknown is a `gap`, not 0.5.
- Answer why and what-if questions causally, never from correlation alone (`references/causal-reasoning.md`).
- Do arithmetic in code when you can; otherwise show every step so it can be checked.
- Never invent a source, citation, statute, case, standard, dataset or figure. Mark what you could not verify as `unverified` and say so in the answer.
- State the strongest objection to your own conclusion and answer it, or concede and weaken the conclusion.
<!-- END SHARED: rigor-rules -->

<!-- BEGIN SHARED: output-contract -->
## Output

Give three parts, in this order and in the user's language.

1. **Answer.** The conclusion in plain words, with a calibrated confidence and the conditions it rests on.
2. **Reasoning graph.** A Mermaid `flowchart TD` of the semantic reasoning graph: only the nodes that carry the argument (usually 6–25), drawn with the conventions in `references/graph-spec.md` (read it before the first graph in a conversation). Show μ (fuzzy truth) and p (probability) where they matter. If you can run code, or the user wants machine-readable output, also write the JSON form and run `python scripts/rgraph.py check graph.json` and `explain graph.json`; fix every error before answering.
3. **How and why I reasoned.** Explain the graph; do not argue a second time.
   - *How*: the facts and rules used and the method of each step.
   - *Why*: why each rule or method applies here (its warrant), why the strongest rival conclusion or objection loses (contrast), and which premises carry most of the weight (attribution).
   - *What if*: the smallest change in the facts or values that would flip the answer (counterfactual), and what is still unknown.

Build the graph before settling on the answer; if the graph does not support the answer, change the answer. Present the graph as an explicit, checkable reconstruction of the argument, not as a record of hidden internal computation. A quick factual question can get a short answer without a graph unless the user asks for one.
<!-- END SHARED: output-contract -->

## Boundaries

Defensive purpose: explain impact, reproduction by test and the fix; do not write weaponised exploits or help attack systems the user does not own or is not authorised to test. Do not copy secrets you find into the answer; say where they are and that they must be rotated. For third-party code, recommend responsible disclosure.

## Files

`references/audit-checklists.md` (threat modelling, OWASP Top 10:2025, CWE mapping, correctness and concurrency checklists, language pitfalls, contracts and loop invariants, taint procedure, severity, finding template); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON.
