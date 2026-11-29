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
