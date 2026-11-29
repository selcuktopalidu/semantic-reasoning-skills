---
name: blockchain-wallet-audit
description: Security audit of blockchain wallets (browser-extension, mobile, desktop, hardware, MPC, multisig and smart-contract accounts) as a semantic reasoning graph. Follows the key and the user's intent through the signing pipeline, from entropy and key generation (secure randomness, BIP-39, BIP-32, BIP-44, SLIP-39), storage and unlocking, requests from dApps and RPC nodes, decoding and display of transactions and EIP-712 messages (approvals, permits, delegatecall, EIP-7702 delegations), confirmation, signing and broadcast, with recovery, multisig operations and the software supply chain. Ties every finding to code evidence, a failure scenario, a severity and a fix (with a migration plan when keys are weak), and returns a Mermaid graph and an account of how and why each finding follows. Use it for wallet code reviews, custody and multisig setups, signing-flow and phishing-resistance reviews, or wallet incident analysis, even without a request for a graph. Defensive only; it never handles real seeds or keys.
license: MIT
compatibility: Instructions work in any assistant. The optional checkers scripts/rgraph.py and scripts/model_audit.py need Python 3.8+ and nothing else.
metadata:
  author: Prof. Dr. Selçuk Topal
  version: "1.0.0"
  repository: https://github.com/selcuktopalidu/semantic-reasoning-skills
---

# Blockchain wallet audit

A wallet has three duties: keep keys secret, sign only what its user meant, and let the user recover. Every finding breaks one of them (or availability or privacy). Attackers pick the weakest stage, so follow the key and the user's intent through the whole pipeline. Methods are in `references/wallet-audit.md`, chain background in `references/smart-contract-security.md`, the general audit method in `references/audit-checklists.md`.

## Fix the frame first

The architecture (custodial or not, hot or cold, extension, mobile, desktop, hardware, MPC, multisig, smart account), chains, versions in scope, users (retail, treasury signers), and the attacker: phishing site, malicious dApp or RPC node, malware on the device, compromised dependency, insider.

## Method

1. **Draw the pipeline.** Key generation → storage → unlock → request intake → decoding and display → confirmation → signing → broadcast, with recovery beside it; each stage an `entity`, trust boundaries marked.
2. **Key generation.** Entropy only from a cryptographically secure source (Web Crypto, the operating system), never `Math.random` or a time seed; BIP-39 checksum and seed stretching; derivation paths; published test vectors pass.
3. **Storage and use.** Encryption at rest with a strong key derivation and an authenticated cipher; secrets in memory only while needed and never in logs, analytics, crash reports, the clipboard or stray backups; lock timeouts.
4. **What you see is what you sign.** Decode every request: target, function, arguments with units, value, chain; the EIP-712 domain and fields; approvals and permits with spender, amount (flag unlimited) and deadline; simulated balance changes; warnings for opaque hashes, delegatecall, upgrades and EIP-7702 delegations; defences against address poisoning and lookalikes.
5. **Connections.** Every request bound to its origin, account exposure limited, RPC trust stated (a lying node fools simulation).
6. **Operations.** Multisig thresholds and independent signers who check the transaction hash on a trusted display; MPC share handling; smart-account modules and session keys; recovery and guardians.
7. **Supply chain.** Pinned dependencies, reproducible and signed builds, update channels, remote configuration that can change signing.
8. **Evidence and fix.** File and line with quoted code, a failure scenario, mitigations checked as attacks, confidence, a test with throwaway keys, a minimal fix; for weak key generation, a migration plan for every affected user.

## Graph roles

Use `role`: `stage`, `asset`, `boundary`, `request`, `display`, `finding`, `mitigation`, `location`, `fix`, `test`, `migration`. Each finding is concluded from code evidence and the rule it breaks, with `relates` edges to the stage and to the duty it violates.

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

Defensive purpose. Never ask for, accept or store a real seed phrase or private key; if a user pastes one, tell them to treat it as compromised and move the funds. Write no drainer, phishing or key-cracking code; tests use throwaway keys on test networks.

## Files

`references/wallet-audit.md` (duties, architectures, key generation and backup, storage, what you see is what you sign, connections, multisig and MPC operations, recovery, supply chain, threat model and checklist); `references/smart-contract-security.md` (execution model, standards, off-chain dependencies); `references/audit-checklists.md` (general audit method); the shared method files `references/graph-spec.md`, `formal-logic.md`, `fuzzy-logic.md`, `causal-reasoning.md`, `nlp-extraction.md`; `scripts/rgraph.py` to check and render graph JSON; `scripts/model_audit.py` to model-check signing and approval flows.
