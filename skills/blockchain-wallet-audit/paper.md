# What You See Is What You Sign: An Evidence-Bound Audit Skill for Blockchain Wallets

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-12 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

A blockchain wallet stands between a person's intent and an irreversible transfer of value. It has three duties: keep keys secret, sign only what its user meant, and let the user recover. Losses arise when any stage of the pipeline that serves these duties fails. That pipeline runs from key generation through storage, the intake of requests from applications, their decoding and display, and confirmation, to signing and broadcast. The display stage has become the decisive one, as large thefts through interfaces that showed signers something other than what they signed have demonstrated. This report presents an open Agent Skill that audits a wallet stage by stage and records each finding as an argument in a semantic reasoning graph. Findings rest on quoted code, the rule they break and a concrete failure scenario, and the usual defences ("users can read the raw data") appear as objections that must be answered. Remedies distinguish fixes from migrations, because a key generated weakly stays weak after the code is patched. A worked case on a hypothetical browser-extension wallet shows two findings, seed entropy drawn from a non-cryptographic generator and permits signed without decoding, and the explanations the graph yields for them.

**Keywords:** cryptocurrency wallets; key generation; randomness; BIP-39; EIP-712; permit; blind signing; phishing; argumentation; explainable AI; large language models

---

## 1. Introduction

In February 2025 attackers took about $1.5 billion in ether from the exchange Bybit, and the FBI attributed the theft to North Korea (Federal Bureau of Investigation, 2025). The signers of the exchange's multisig wallet were not careless and did not lose their keys. They approved, through a compromised web interface, a transaction that replaced their wallet's implementation contract while the screen showed them a routine transfer. The keys did exactly what they were told to do. What failed was the link between what the signers saw and what they signed.

The phrase "what you see is what you sign" was coined for electronic signatures long before blockchains (Landrock & Pedersen, 1998), and its point has only sharpened. A digital signature binds the signer to a string of bytes; it binds them to a meaning only if the system that showed them the bytes rendered that meaning faithfully. In a wallet, that rendering is the job of the software being audited.

The skill presented here treats a wallet as a pipeline with three duties and audits every stage, because attackers choose the weakest one. It follows the code-audit skill (Topal, 2026b) in its evidential discipline and the framework report (Topal, 2026a) in its use of a semantic reasoning graph. Section 2 sets out the duties and the pipeline, Sections 3 and 4 the two stages where wallets fail most instructively, Section 5 a worked case, and Sections 6 and 7 a discussion and the limitations.

## 2. Three duties and a pipeline

The duties are secrecy, intent and recovery: keep keys secret, sign only what the user meant, and let the user regain control after a loss. Availability and privacy follow. Table 1 maps the duties onto the stages of the pipeline and lists, for each stage, the failures the skill looks for first.

*Table 1. Stages of the signing pipeline, the duty each serves, and typical failures.*

| stage | duty | failures to look for |
|---|---|---|
| key generation | secrecy | entropy from a non-cryptographic or time-seeded generator; wrong derivation paths |
| storage and unlock | secrecy | weak key derivation; secrets in logs, analytics, clipboard or backups; no lock timeout |
| request intake | intent | requests not bound to their origin; accounts exposed to every site; trusted RPC that lies |
| decoding and display | intent | raw data or hashes shown instead of meaning; approvals and permits not decoded; no warning on delegatecall, upgrades or delegations |
| confirmation and signing | intent | signer cannot check the transaction hash on a trusted display |
| recovery | recovery | backups never verified; guardian changes without delay; support desks open to social engineering |

The skill asks the assistant to draw this pipeline for the wallet under review, with its trust boundaries, and to apply the STRIDE questions to each stage (Shostack, 2014). Each finding then attaches to the stage it breaks and the duty it violates, so that the graph also serves as a map of where the wallet is weak.

## 3. Randomness: the quiet failure

Key generation fails silently. A seed drawn from a weak generator looks exactly like one drawn from a strong generator, and the wallet works perfectly until someone enumerates the small space the weak generator could produce. The history of such failures is long. A large-scale scan of network devices found widespread weak and shared keys traced to poor entropy at boot (Heninger, Durumeric, Wustrow & Halderman, 2012). In the cryptocurrency setting, the "Milk Sad" weakness in Libbitcoin Explorer seeded its generator with 32 bits of system time (CVE-2023-39910). A popular vanity-address generator expanded a 32-bit seed into private keys, and keys it had produced were brute-forced in 2022.

The rule is simple: entropy must come from a cryptographically secure source, such as the operating system or, in browsers, the Web Crypto API (MITRE, CWE-338). The mnemonic and derivation standards, BIP-39 for mnemonics, BIP-32 for hierarchical derivation and BIP-44 for paths (Palatinus, Rusnak, Voisine & Bowe, 2013; Wuille, 2012; Palatinus & Rusnak, 2014), assume that this rule holds and say nothing that would repair a violation. The skill checks the source of entropy before anything else and asks for a test that fails if the keyring ever calls a non-cryptographic generator. When the rule has been broken, it requires a migration. Every seed created by the weak code is compromised, and patching the code protects only seeds created afterwards.

## 4. Signing: where intent is lost

Ethereum's typed-data standard, EIP-712, exists so that wallets can show structured messages instead of opaque hashes. It binds each message to a domain (contract, chain and version) and gives its fields names and types (Bloemen, Logvinov & Evans, 2017). The standard makes faithful display possible but does not perform it, and a wallet that shows typed data as raw JSON has thrown away most of the benefit. The gap is widest for permits (Lundfall, 2020). A permit grants a token allowance through an off-chain signature, so no transaction is ever sent from the user's account and no transaction preview ever appears. The spender submits the signature later and moves the tokens. For a phishing page, a permit is the ideal request: free for the user, invisible on chain until it is used, and unlimited if the user does not read a 78-digit number.

The skill therefore treats display as a security boundary. It asks whether every request is decoded into human terms (target, function, arguments with units, value, chain), whether EIP-712 domains are shown, and whether approvals and permits get special treatment: spender, amount with unlimited values flagged, and deadline. It also asks whether the resulting changes are simulated and shown, and whether delegatecall, implementation changes and account delegations trigger warnings. The Bybit theft adds a point that no wallet code can fix alone. Multisig signers should check the transaction hash on a trusted display against an independent computation before signing, and the audit of a treasury wallet includes that procedure.

## 5. A worked case

Lantern is a hypothetical browser-extension wallet. Its keyring fills sixteen bytes of entropy with `Math.random()` and passes them straight to the BIP-39 encoder. Its typed-data screen shows the requesting site and a collapsed raw-JSON view, with no special handling for permits. Figure 1 shows the argument the skill builds, as the outline that `rgraph.py` prints: each conclusion, the step that yields it, the premises of the step, and the attacks with their answers.

*Figure 1. The two findings of the Lantern audit as an argument outline (`rgraph.py render --format outline` on `examples/graphs/blockchain-wallet-audit.json`).*

<!-- BEGIN GENERATED: outline-blockchain-wallet-audit -->
```text
[C1] conclusion: Every seed Lantern has created comes from Math.random and must be treated as compromised (critical)  (v 0.90)
  ⇐ [I1] step deduction.modus_ponens  (MP · v 0.95)
    ├─ [E1] evidence: create.js:12 fills the 16 entropy bytes with Math.random()
    ├─ [E2] evidence: create.js:13 turns those bytes straight into the mnemonic; no other entropy is mixed in
    ├─ [E3] evidence: The ECMAScript standard does not require Math.random to be cryptographically secure, and V8 implements it with the xorshift128+ generator  (p 0.95)
    ├─ [R1] rule: Seed entropy must come from a cryptographically secure generator (CWE-338: use of a cryptographically weak generator)
  ✗ attacked by: [X1] objection: Browsers seed Math.random from the operating system, so its output is unpredictable in practice  (μ 0.30)
    ✗ attacked by: [E4] evidence: A strong seed does not make the stream secret: the generator's 128-bit state fixes every later output and can be recovered from outputs observed elsewhere in the same page  (p 0.90)

[C2] conclusion: Lantern blind-signs permits: one click on a phishing site can grant an unlimited token allowance (high)  (v 0.95)
  ⇐ [I2] step deduction.modus_ponens  (MP · v 1.00)
    ├─ [E5] evidence: SignTypedData.jsx:40-48 shows the requesting site and a collapsed raw-JSON view; Permit messages get no decoding of spender, value or deadline
    ├─ [E6] evidence: An ERC-2612 permit is signed off chain and costs no gas; the spender can later submit it and move the approved tokens, so no transaction preview ever appears
    ├─ [R2] rule: A wallet must show what a signature authorises in the terms that carry risk: for EIP-712 the domain and decoded fields, for a permit the spender, amount and deadline
  ✗ attacked by: [X2] objection: Users can expand the raw data and read the permit themselves  (μ 0.40)
    ✗ attacked by: [E7] evidence: Raw typed data shows bare addresses and integers in base units; an unlimited allowance appears as a 78-digit number  (p 0.95)
```
<!-- END GENERATED: outline-blockchain-wallet-audit -->

The seed finding is critical, with support 0.90. Three facts are jointly necessary: the code at line 12, the code at line 13, and the fact that `Math.random` is not a cryptographically secure generator. The attribution gives them equal shares (0.29 each), and the counterfactual analysis names each as a premise whose loss would overturn the finding. The objection that browsers seed the generator from the operating system confuses a good seed with a secret stream. The generator's internal state fixes every later output, and outputs observed elsewhere in the same page can reveal it. The answer is strong but not certain (p 0.9), and that uncertainty is what keeps the finding at 0.90. The remedy attached to the finding is a migration: new entropy code, a test against regression, and a guided move of every affected user to a new seed. The graph keeps open which released versions and how many users are affected, because the code does not show it.

The permit finding is high, with support 0.95. Its two decisive facts are the screen and the way permits work, with 0.45 of the support each. The defence that users can expand and read the raw data is answered by what the raw data looks like, and the answer carries 0.09.

## 6. Discussion

The pipeline framing changes what an audit report says. A list of findings ordered by severity tells a wallet team what to fix. A graph that attaches each finding to a stage and a duty also tells them where their design is weak. Here the design delegates both entropy and meaning to code that was never meant to provide them. The same structure applies to wallets of other architectures. For a hardware wallet, the questions about display move to the device and its clear-signing support. For MPC wallets, key generation becomes a distributed protocol whose own assumptions enter the graph (Gennaro & Goldfeder, 2018). For smart accounts, validation logic and module permissions join the pipeline.

The distinction between a fix and a migration deserves emphasis because it is easy to miss. Most software defects are repaired when the code is. Defects in key generation are not, since their damage is already embedded in keys held by users, and the graph makes the difference explicit by attaching a migration action and a gap for its scope. The objections in the graph are not straw men. They are the arguments a wallet team would actually raise, answered with evidence the team can check.

## 7. Limitations

The skill reviews code, configuration and procedures; it cannot see the security of the devices on which a wallet runs, and malware with control of a device defeats most of the checks described here. Its reading of code can be wrong, which is why findings are confirmed by tests where possible. These tests use throwaway keys on test networks, and the skill never asks for, accepts or stores real seed phrases. The worked case is constructed, and the method has not been evaluated empirically. Useful evaluations would include audits of open-source wallets against their published vulnerability histories, and a corpus of signing requests, benign and malicious, to measure how often the display checks would have shown a user what a request really did.

## 8. Conclusion

A wallet is trustworthy when what its user sees is what its user signs, the keys it creates come from real randomness, and the user can recover. Auditing it stage by stage, with each finding written as an argument from quoted code and each remedy marked as a fix or a migration, gives wallet teams and their users an explanation they can check.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/blockchain-wallet-audit`; worked case in `examples/blockchain-wallet-audit.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Bloemen, R., Logvinov, L., & Evans, J. (2017). *EIP-712: Typed structured data hashing and signing*. Ethereum Improvement Proposals. https://eips.ethereum.org/EIPS/eip-712

Federal Bureau of Investigation. (2025, February 26). *North Korea responsible for $1.5 billion Bybit hack* (Public Service Announcement I-022625-PSA). https://www.ic3.gov/PSA/2025/PSA250226

Gennaro, R., & Goldfeder, S. (2018). Fast multiparty threshold ECDSA with fast trustless setup. In *Proceedings of the 2018 ACM SIGSAC Conference on Computer and Communications Security (CCS '18)* (pp. 1179–1194).

Heninger, N., Durumeric, Z., Wustrow, E., & Halderman, J. A. (2012). Mining your Ps and Qs: Detection of widespread weak keys in network devices. In *Proceedings of the 21st USENIX Security Symposium* (pp. 205–220).

Landrock, P., & Pedersen, T. (1998). WYSIWYS? – What you see is what you sign? *Information Security Technical Report, 3*(2), 55–61.

Lundfall, M. (2020). *ERC-2612: Permit extension for EIP-20 signed approvals*. Ethereum Improvement Proposals. https://eips.ethereum.org/EIPS/eip-2612

MITRE. *CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)*. https://cwe.mitre.org/data/definitions/338.html

National Vulnerability Database. *CVE-2023-39910* (Libbitcoin Explorer weak entropy, "Milk Sad"). https://nvd.nist.gov/vuln/detail/CVE-2023-39910

Palatinus, M., & Rusnak, P. (2014). *BIP 44: Multi-account hierarchy for deterministic wallets*. Bitcoin Improvement Proposals.

Palatinus, M., Rusnak, P., Voisine, A., & Bowe, S. (2013). *BIP 39: Mnemonic code for generating deterministic keys*. Bitcoin Improvement Proposals.

Shostack, A. (2014). *Threat Modeling: Designing for Security*. Wiley.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

Topal, S. (2026b). *Evidence-Bound Code Audits: Contracts, Taint Paths and Argument Graphs for Explainable Software Review* (Technical Report SRS-2026-08). İzmir Demokrasi University.

Wuille, P. (2012). *BIP 32: Hierarchical deterministic wallets*. Bitcoin Improvement Proposals.

## How to cite

```bibtex
@techreport{topal2026wallet,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {What You See Is What You Sign: An Evidence-Bound Audit Skill for Blockchain Wallets},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-12},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
