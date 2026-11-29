# Smart contract and on-chain security

Shared by the blockchain audit skills. The general method (threat model, taint analysis, contracts, severity, finding template) is in `references/audit-checklists.md`; this file adds what is specific to code that runs on a public chain.

## Contents
1. Evidence to collect before reading code
2. The execution model in brief
3. OWASP Smart Contract Top 10:2026
4. Defect families and what to check
5. Token and account standards
6. Oracles
7. Upgradeability and privileged roles
8. Invariants and three ways to check them
9. Off-chain dependencies: keys, signing interfaces, custodians, bridges
10. Tools as evidence
11. Severity of on-chain findings
12. Defensive boundary and disclosure

## 1. Evidence to collect before reading code

Chain and network; contract addresses; verified source that matches the deployed bytecode, with compiler version and settings; for a proxy, the implementation and admin addresses read from the EIP-1967 storage slots; constructor and initializer arguments; the holder of every privileged role (owner, admin, minter, pauser, agent) and whether it is an externally owned account, a multisig (m of n) or a timelock (delay); deployment scripts; earlier audits and the status of their fixes; the documents that state what the system promises (white paper, offering documents, terms); and the off-chain parties it relies on (oracle operators, custodians, keepers, relayers, transfer agents). Each item is an `evidence` node with its source. A claim about deployed behaviour needs the deployed code, not the repository's main branch.

## 2. The execution model in brief

- Every `public` or `external` function can be called by anyone, directly, with any arguments, in any order, and combined with other calls in one transaction. A restriction enforced only by a website or app is not a control.
- `msg.sender` is the immediate caller; `tx.origin` is the account that started the transaction and must not be used for authorisation.
- An external call hands control to the callee, which may call back before the caller has finished (reentrancy, including read-only reentrancy through view functions that read half-updated state).
- `delegatecall` runs another contract's code on the caller's storage; proxies depend on it, so storage layouts must line up across versions.
- A transaction is atomic: a revert undoes all of it. Low-level calls report failure by returning `false`, not by reverting.
- Solidity 0.8 and later revert on overflow except inside `unchecked` blocks. Division truncates and there is no floating point, so the rounding direction is a design decision; ERC-4626, for example, asks vaults to round in their own favour.
- Pending transactions are public, so the order in which they are included can be exploited (front-running, sandwiching, other forms of miner or maximal extractable value).
- Block timestamps and other block data are chosen or known by block producers, so they are not a source of randomness.
- Since EIP-6780 (2024), `SELFDESTRUCT` deletes a contract only when it is called in the transaction that created it; designs that relied on deleting and redeploying contracts no longer work.
- Loops over arrays that users can lengthen can exceed the block gas limit and block a function for everyone.

## 3. OWASP Smart Contract Top 10:2026

SC01 Access Control Vulnerabilities; SC02 Business Logic Vulnerabilities; SC03 Price Oracle Manipulation; SC04 Flash Loan–Facilitated Attacks; SC05 Lack of Input Validation; SC06 Unchecked External Calls; SC07 Arithmetic Errors (Rounding and Precision); SC08 Reentrancy Attacks; SC09 Integer Overflow and Underflow; SC10 Proxy and Upgradeability Vulnerabilities. The archived 2025 edition also listed insecure randomness and denial of service, which remain worth checking. The list is about contract code; losses through stolen keys, compromised signing interfaces or phishing need the checks of §9 as well. Cite the category and, where one fits, the CWE.

## 4. Defect families and what to check

- **Access control.** For every state-changing function: who may call it, how that is enforced, and how the role was assigned. Unprotected initializers on proxies and on bare implementations; one-step ownership transfers; roles that cannot be revoked. For signature-based authorisation: a nonce, the chain id, the verifying contract and a deadline in what is signed; a library that rejects malleable signatures; `ecrecover` returning the zero address on failure.
- **Business logic.** The protocol's invariants (§8) and its order of steps: can a step be skipped, repeated or taken out of order? Share and asset accounting, the order in which fees accrue, and first-depositor (donation) attacks on vaults.
- **Flash loans.** Any check that depends on a balance, a price or a vote count observable within one transaction can be met with borrowed capital; use snapshots or checkpoints, not current balances.
- **Input validation.** Zero addresses and amounts, mismatched array lengths, and bounds on parameters an administrator can set (a fee with no cap).
- **External calls.** Return values of low-level calls and of tokens that return nothing (use a safe-transfer wrapper); callbacks from token standards with hooks; pull rather than push payments, so that one failing recipient cannot block the rest.
- **Arithmetic.** Rounding direction; division before multiplication; tokens with different decimals (6 against 18); casts from signed to unsigned (a negative `int256` becomes a huge `uint256`) and narrowing casts.
- **Reentrancy.** Checks, then effects, then interactions; guards that cover every function sharing the state; cross-contract and read-only reentrancy.
- **Randomness and ordering.** Verifiable randomness or commit–reveal instead of block data; slippage limits and deadlines on trades.
- **Denial of service.** Unbounded loops; a single external call whose failure stops the system; reliance on a token that can freeze addresses.
- **Bridges.** How messages are verified, replay across chains, and who controls the validator or signer set.

## 5. Token and account standards

- **ERC-20.** Missing return values; fee-on-transfer and rebasing tokens that break "received equals sent"; the approve race; unlimited approvals; tokens whose issuer can pause or blocklist.
- **EIP-712 and ERC-2612.** Typed data with a domain (name, version, chain id, verifying contract) that prevents replay across contracts and chains; permit lets an off-chain signature set an allowance, which makes it a favourite of phishing pages.
- **ERC-4626.** Tokenised vaults: preview functions, rounding that favours the vault, and inflation of the share price by donations to an empty vault.
- **ERC-3643.** Permissioned tokens for regulated assets: an identity registry, a compliance module consulted on transfers, and agent roles that can freeze, force-transfer and recover tokens.
- **ERC-4337.** Account abstraction through user operations, an entry point contract, bundlers and paymasters.
- **EIP-7702.** Part of the Pectra upgrade (2025): an externally owned account can delegate its code to a contract; a malicious delegation gives that contract control of the account.

## 6. Oracles

- A spot price read from an automated market maker can be moved within one transaction; prefer time-weighted prices or independent feeds, and check liquidity depth.
- Pushed price feeds: check the update time against the feed's heartbeat, that the answer is positive, the decimals, and on rollups the sequencer-uptime feed; decide in advance what happens when the feed is stale (pause, fall back, revert) and fail closed.
- Feeds for off-chain values (net asset value, proof of reserves): who computes and publishes them, how often, under whose signature, with what deviation threshold. An on-chain value is only as good as the process behind it.

## 7. Upgradeability and privileged roles

Patterns: transparent proxies, UUPS proxies (upgrade logic in the implementation), beacons and diamonds. Check that the implementation cannot be initialised by a stranger, that storage layouts stay compatible across versions (append only, gaps, or namespaced storage as in ERC-7201), that the upgrade function is authorised, who holds the admin key, and whether a timelock gives users time to exit before an upgrade takes effect. List every emergency power (pause, freeze, force transfer, mint, change of fees or rates) with its holder and safeguards. A power that is intended is still a trust assumption, and users must be told about it; report it as such rather than leaving it out.

## 8. Invariants and three ways to check them

Write the invariants before reading the code: conservation (balances sum to the total supply), solvency (assets cover liabilities), backing (supply never exceeds reserves), monotonicity (the share price falls only on recorded losses), access (only a given role changes a given parameter), liveness (users can always withdraw while the system is not paused, and a pause can be lifted), and bounds on parameters.

Check each one three ways:

1. **By reading.** For each function, argue that it preserves the invariant: a Hoare-style argument from its `require` statements (preconditions) to its effects.
2. **By tests.** Invariant and fuzz tests (Foundry, Echidna) call the contract in random sequences and check the property after every call.
3. **By model checking.** Abstract the protocol into a state machine for `scripts/model_audit.py`: control states for its phases, small integer variables for balances counted in units, one transition per external function whose guard copies the `require` statements and whose effect copies the state changes, the invariants as conditions, and bounds that keep the search finite. Every reported trace is a shortest sequence of calls that breaks a property; turn it into a unit test against the real code. The abstraction is an `assumption` (model fidelity) and stays a `gap` until a test reproduces the trace.

```json
{
  "kind": "efsm", "name": "Mint and redeem", "initial": "operating",
  "variables": {"supply": 0, "reserves": 0, "in_transit": 0},
  "bounds": {"supply": [0, 2], "reserves": [0, 2], "in_transit": [0, 1]},
  "transitions": [
    {"id": "t1", "from": "operating", "to": "operating", "event": "deposit_initiated",
     "guard": [["in_transit", "==", 0]], "effect": [["in_transit", "+=", 1]]},
    {"id": "t2", "from": "operating", "to": "operating", "event": "mint",
     "guard": [["supply", "<", {"var": "reserves"}]], "effect": [["supply", "+=", 1]]}
  ],
  "invariants": [{"id": "inv1", "text": "supply never exceeds reserves",
                  "condition": [["supply", "<=", {"var": "reserves"}]]}]
}
```

A sum such as reserves plus deposits in transit is tracked as its own variable, updated by every transition that changes either part.

## 9. Off-chain dependencies: keys, signing interfaces, custodians, bridges

- **Keys.** Who holds each privileged key, on what device, under what threshold; whether the signers are independent; records of key ceremonies; rotation and revocation.
- **Signing interfaces.** A multisig is as strong as what its signers actually see. In February 2025 attackers who had compromised the Safe{Wallet} front end through a developer's machine led Bybit's signers to approve a transaction that replaced the wallet's implementation contract, and about 401,000 ETH, roughly $1.46 billion, left its cold wallet. The interface is part of the attack surface, and a hardware signer helps only if it shows what is being signed.
- **Custodians, banks and transfer agents.** Agreements, segregation of client assets, attestations; their failure happens off the chain but is part of the risk.
- **Bridges and wrapped assets.** Whose keys or proofs secure them.
- **Software supply chain.** Packages that a dApp or wallet loads at run time; in December 2023 a malicious release of Ledger's Connect Kit library, published after a former employee's account was phished, put a wallet drainer on the sites that used it.

## 10. Tools as evidence

Static analysis (Slither), property-based fuzzing (Echidna, Foundry invariant tests), symbolic execution (Mythril) and formal verification (the Solidity SMTChecker, Certora) find candidates and sometimes proofs. Record the tool, version and configuration, and treat each result as evidence to verify, never as a finding in itself.

## 11. Severity of on-chain findings

Impact: direct loss of funds, permanent or temporary freezing of funds, insolvency, governance takeover, broken compliance, griefing. Likelihood: who can trigger it (anyone, any holder, a privileged role, only with a stolen key), the capital or timing it needs, and its preconditions. Bug-bounty severity schemes rank direct theft, permanent freezing and insolvency as critical. A finding that needs a privileged role is reported with the role's holder and safeguards, as a trust assumption the users carry.

## 12. Defensive boundary and disclosure

Demonstrate a defect with a failing test on a local chain or a local fork, never with a transaction on a live network; do not write attack scripts against deployed contracts. For a live vulnerability in someone else's contract, use the project's security contact or bug bounty and coordinated disclosure, and if funds are at immediate risk say so plainly and point to the project's emergency procedures through its official channels.
