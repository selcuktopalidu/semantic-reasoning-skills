# Auditing blockchain wallets

## Contents
1. What a wallet must guarantee
2. Architectures
3. Key generation and backup
4. Key storage and use
5. What you see is what you sign
6. Connecting to applications
7. Multisig, MPC and smart accounts in operation
8. Recovery
9. Software supply chain and updates
10. Threat model, graph pattern and checklist

## 1. What a wallet must guarantee

Three duties: keep keys secret, sign only what the user intended, and let the user recover. Availability (the user can always move funds) and privacy (addresses and balances are not linked to the person without consent) come next. Every finding is a break in one of these, and the attacker chooses the weakest stage of the pipeline, so audit all of it.

## 2. Architectures

Custodial wallets (a provider holds the keys: audit its controls and its recovery procedures) and non-custodial ones; hot (online) and cold (offline) signers; software wallets (browser extension, mobile, desktop); hardware wallets with a secure element and their own display; MPC or threshold-signature wallets, where key shares sign jointly and no full key is ever assembled (for ECDSA, Gennaro and Goldfeder 2018); multisig contracts such as Safe; smart accounts under ERC-4337, and externally owned accounts that delegate to code under EIP-7702.

## 3. Key generation and backup

- **Entropy** comes only from a cryptographically secure generator: the operating system, or `crypto.getRandomValues` in browsers. `Math.random` is not one (the ECMAScript standard does not require it to be, and engines use fast generators whose state can be recovered from outputs), and neither is anything seeded with the time (CWE-338).
- **BIP-39** turns 128–256 bits of entropy plus a checksum into a mnemonic and stretches it to a seed with PBKDF2 (2048 iterations), with an optional passphrase. **BIP-32** derives keys hierarchically; an extended public key together with any non-hardened child private key reveals the parent private key, so extended public keys need care. **BIP-44** fixes the derivation paths (m/44'/60'/0'/0/i for Ethereum). **SLIP-39** splits a backup into shares with Shamir's (1979) scheme.
- **Failures seen in practice.** The "Milk Sad" weakness in Libbitcoin Explorer (CVE-2023-39910) seeded its generator with 32 bits of system time; the Profanity vanity-address tool expanded a 32-bit seed into private keys, and keys it had produced were brute-forced in 2022, one theft from Wintermute costing about $160 million. A generator that looks random can still have a tiny search space.
- **Tests.** The published BIP-39 and BIP-32 test vectors must pass; a test should fail if the keyring ever calls a non-cryptographic generator.
- **Migration.** Seeds created by a weak generator must be treated as compromised: users need new seeds and a guided move of funds, not just a patched release.

## 4. Key storage and use

Encryption at rest with a memory-hard key derivation (scrypt, Argon2) or a high-iteration PBKDF2 and an authenticated cipher; the Ethereum keystore format uses scrypt or PBKDF2 with AES-128-CTR and a MAC. Browser-extension storage is not encrypted by the browser, so the wallet must encrypt what it stores. Keys and seeds stay in memory only while needed; never in logs, analytics, crash reports, the clipboard, screenshots or unintended cloud backups. Lock after inactivity. On phones, use the platform's hardware-backed keystore to wrap the seed.

## 5. What you see is what you sign

The user approves what the wallet shows, so the display is a security boundary.

- Decode every transaction into human terms: target contract and its name, function, arguments with units, value, chain.
- For EIP-712 typed data, show the domain (verifying contract, chain id) and the decoded fields; never ask the user to approve raw JSON or an opaque hash.
- Give approvals special treatment: ERC-20 `approve`, ERC-2612 `permit`, Permit2, NFT `setApprovalForAll`. Show the spender, the amount (flag unlimited amounts, 2^256 − 1) and the deadline. A permit is signed off chain and costs no gas, so no transaction preview ever appears; the spender can use it later.
- Simulate the request and show the resulting balance and allowance changes, remembering that the simulation trusts the RPC node.
- Warn on `delegatecall` in multisig transactions, on changes of a contract's implementation, and on EIP-7702 delegations.
- Defend against address poisoning (lookalike addresses planted in the history), clipboard hijacking and lookalike names.
- With hardware wallets, prefer clear signing on the device's display; a device in blind-signing mode only confirms a hash.

## 6. Connecting to applications

Requests arrive through an injected provider (EIP-1193, with multi-wallet discovery under EIP-6963) or a relayed session such as WalletConnect. Bind every request to the origin that sent it (in an extension, check the sender of every message between content script and background), limit which accounts a site can see, rate-limit pop-ups, and keep phishing-domain lists current. The RPC node is trusted for state and simulation; a malicious node can lie about both.

## 7. Multisig, MPC and smart accounts in operation

Thresholds and signer independence (different people, devices and places); each signer checks the transaction hash on a trusted display against an independent computation before signing; extra review for `delegatecall` and implementation changes. In February 2025 Bybit's signers approved, through a compromised Safe{Wallet} interface, a transaction that replaced their wallet's implementation; the interface showed a routine transfer. For MPC: share refresh, share backup, the policy engine and who runs the co-signer. For smart accounts: validation logic, paymaster trust, module permissions, session keys with limits and expiry. For EIP-7702: which delegation targets the wallet allows and how a delegation is revoked.

## 8. Recovery

The backup flow (the user proves they wrote the phrase down), social recovery with guardians (threshold, delays on guardian changes), inheritance arrangements, and custodial recovery, where identity checks are themselves an attack surface (SIM swaps, social engineering of support staff).

## 9. Software supply chain and updates

Pinned dependencies with lockfiles, reproducible and signed builds, review of extension-store releases, and an update channel that cannot be used to ship a drainer; remote configuration or feature flags that can change signing behaviour; third-party SDKs (analytics, error reporting) running in the same context as keys. In December 2023 a malicious release of Ledger's Connect Kit library, published after a former employee's account was phished, put a wallet drainer on the sites that loaded it.

## 10. Threat model, graph pattern and checklist

Apply STRIDE to each stage of the pipeline: key generation → storage → unlock → request intake → decoding and display → confirmation → signing → broadcast, with recovery beside it. In the graph each stage is an `entity`; a finding is concluded from quoted code and the rule it breaks, with `relates` edges to the stage and to the duty (secrecy, intent, recovery). The usual objections — "users can read the raw data", "the browser is a safe place", "only trusted sites connect" — become `objection` nodes answered by evidence. Gaps: which released versions contain the defect, how many users are affected, device compromise.

Checklist: entropy source and test vectors; derivation paths; encryption at rest and key derivation; secrets kept out of logs and telemetry; lock timeout; decoding of transactions and typed data; approval and permit display; simulation; delegatecall, upgrade and EIP-7702 warnings; address-poisoning defences; origin binding; RPC trust; multisig and MPC procedures; recovery; dependencies, builds and updates; migration plan for weak keys.
