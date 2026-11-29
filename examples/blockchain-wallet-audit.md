# Example: a seed from `Math.random` and a permit nobody can read

Skill: `blockchain-wallet-audit` · Graph: [graphs/blockchain-wallet-audit.json](graphs/blockchain-wallet-audit.json)

## Question

Lantern is a hypothetical browser-extension wallet. Review its key generation and its screen for signing typed data.

```js
// src/keyring/create.js
export function newMnemonic() {
  const entropy = new Uint8Array(16);
  for (let i = 0; i < 16; i++) entropy[i] = Math.floor(Math.random() * 256);   // line 12
  return bip39.entropyToMnemonic(entropy);                                       // line 13
}
```

```jsx
// src/ui/SignTypedData.jsx, lines 40-48 (summary)
// shows "Signature request from {origin}" and a collapsed <pre>{JSON.stringify(typedData)}</pre>
// nothing special happens when typedData.primaryType === "Permit"
```

## Answer

Two serious findings.

**Critical: weak seeds.** Every seed Lantern creates takes all of its entropy from `Math.random`, which is not a cryptographically secure generator, so every seed it has created must be treated as compromised (support 0.90). Patching the generator is not enough. The fix is `crypto.getRandomValues`, a test that fails if the keyring ever calls `Math.random`, and a guided migration in which every affected user creates a new seed and moves their funds. Which users are affected depends on the release history, which the code does not show.

**High: blind-signed permits.** The typed-data screen shows only the requesting site and raw JSON. A permit is signed off chain and never produces a transaction preview, so a phishing site can obtain an unlimited token allowance with one click while the user never sees the spender, the amount or the deadline (support 0.95). The screen should decode EIP-712 domains and the Permit, Permit2 and approval messages, flag unlimited amounts and unknown spenders, and show the resulting allowance before signing.

## Reasoning graph

<!-- BEGIN GENERATED: mermaid-blockchain-wallet-audit -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Are Lantern's key generation and<br/>signing flow safe?"}
    N1["<b>N1</b> Key generation,<br/>src/keyring/create.js"]
    N2["<b>N2</b> Typed-data signing screen,<br/>src/ui/SignTypedData.jsx"]
    E1[/"<b>E1</b> create.js:12 fills the 16 entropy<br/>bytes with Math.random()"/]
    E2[/"<b>E2</b> create.js:13 turns those bytes<br/>straight into the mnemonic; no<br/>other entropy is mixed in"/]
    E3[/"<b>E3</b> The ECMAScript standard does not<br/>require Math.random to be<br/>cryptographically secure, and V8<br/>implements it with the …<br/><i>p 0.95</i>"/]
    R1[["<b>R1</b> Seed entropy must come from a<br/>cryptographically secure generator<br/>(CWE-338: use of a<br/>cryptographically weak generator)"]]
    I1(("MP · v 0.95"))
    X1[/"<b>X1</b> Browsers seed Math.random from the<br/>operating system, so its output is<br/>unpredictable in practice<br/><i>μ 0.30</i>"\]
    E4[/"<b>E4</b> A strong seed does not make the<br/>stream secret: the generator's<br/>128-bit state fixes every later<br/>output and can be recovered from …<br/><i>p 0.90</i>"/]
    C1(["<b>C1</b> Every seed Lantern has created<br/>comes from Math.random and must be<br/>treated as compromised (critical)<br/><i>v 0.90</i>"])
    G1("<b>G1</b> ? Which released versions used<br/>this generator, and how many<br/>wallets they created")
    T1[\"<b>T1</b> Draw entropy from<br/>crypto.getRandomValues, add a test<br/>that fails if the keyring calls<br/>Math.random, and guide every …"/]
    E5[/"<b>E5</b> SignTypedData.jsx:40-48 shows the<br/>requesting site and a collapsed<br/>raw-JSON view; Permit messages get<br/>no decoding of spender, value or …"/]
    E6[/"<b>E6</b> An ERC-2612 permit is signed off<br/>chain and costs no gas; the<br/>spender can later submit it and<br/>move the approved tokens, so no …"/]
    R2[["<b>R2</b> A wallet must show what a<br/>signature authorises in the terms<br/>that carry risk: for EIP-712 the<br/>domain and decoded fields, for a …"]]
    I2(("MP · v 1.00"))
    X2[/"<b>X2</b> Users can expand the raw data and<br/>read the permit themselves<br/><i>μ 0.40</i>"\]
    E7[/"<b>E7</b> Raw typed data shows bare<br/>addresses and integers in base<br/>units; an unlimited allowance<br/>appears as a 78-digit number<br/><i>p 0.95</i>"/]
    C2(["<b>C2</b> Lantern blind-signs permits: one<br/>click on a phishing site can grant<br/>an unlimited token allowance<br/>(high)<br/><i>v 0.95</i>"])
    T2[\"<b>T2</b> Decode EIP-712 domains and Permit,<br/>Permit2 and approval messages,<br/>flag unlimited amounts and unknown<br/>spenders, and show the resulting …"/]
    N1 -->|contains| E1
    E1 --> I1
    E2 --> I1
    E3 --> I1
    R1 --> I1
    I1 ==> C1
    X1 -.->|attacks| C1
    E4 -.->|attacks| X1
    G1 -->|sets the scope of| T1
    T1 -->|remedies| C1
    N2 -->|contains| E5
    E5 --> I2
    E6 --> I2
    R2 --> I2
    I2 ==> C2
    X2 -.->|attacks| C2
    E7 -.->|attacks| X2
    T2 -->|fixes| C2
    C1 -.->|answers| Q1
    C2 -.->|answers| Q1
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
    class N1,N2 entity
    class E1,E2,E3,E4,E5,E6,E7 evidence
    class R1,R2 rule
    class I1,I2 inference
    class X1,X2 objection
    class C1,C2 conclusion
    class G1 gap
    class T1,T2 action
    linkStyle 6,7,15,16 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-blockchain-wallet-audit -->

<!-- BEGIN GENERATED: check-blockchain-wallet-audit -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Every seed Lantern has created comes from Math.random and must be treated as compromised (critical) | 0.90 | IN |
| C2: Lantern blind-signs permits: one click on a phishing site can grant an unlimited token allowance (high) | 0.95 | IN |
<!-- END GENERATED: check-blockchain-wallet-audit -->

## How and why

Both findings are rule applications, so their weight sits on the evidence that the rule's conditions hold. For the seed, three facts are jointly necessary: line 12, line 13 and the nature of `Math.random`. They share the support equally, and the counterfactual names each of them, because the finding falls if any one turns out false. The objection that browsers seed the generator well (X1) confuses a good seed with a secret stream. The generator's state fixes every later output, so outputs observed anywhere in the same page give the seed material away (E4).

For the permit, the decisive fact is the screen together with how permits work (E6). A transaction would at least produce a preview; a permit never does. The defence that users can read the raw data (X2) is answered by what the raw data looks like (E7): an unlimited allowance is a 78-digit integer.

The action attached to the first finding is a migration, not only a fix. A key that was generated weakly stays weak after the code is patched. The gap G1 marks what the audit cannot see in the code: which versions shipped the generator and how many wallets they created.

<!-- BEGIN GENERATED: xai-blockchain-wallet-audit -->
**What mattered most (attribution).** Each premise's share of the conclusion's support; negative values are premises or objections that pull it down.
- C1 (0.90, against 0.00 with no premise established; Shapley values):
  - E1 +0.29 — create.js:12 fills the 16 entropy bytes with Math.random()
  - E2 +0.29 — create.js:13 turns those bytes straight into the mnemonic; no other entropy is mixed in
  - E3 +0.29 — The ECMAScript standard does not require Math.random to be cryptographically secure, and V8 implements it with the xorshift128+ generator
  - E4 +0.04 — A strong seed does not make the stream secret: the generator's 128-bit state fixes every later output and can be recovered from outputs observed elsewhere in the same page
  - X1 -0.02 — Browsers seed Math.random from the operating system, so its output is unpredictable in practice
- C2 (0.95, against 0.00 with no premise established; Shapley values):
  - E5 +0.45 — SignTypedData.jsx:40-48 shows the requesting site and a collapsed raw-JSON view; Permit messages get no decoding of spender, value or deadline
  - E6 +0.45 — An ERC-2612 permit is signed off chain and costs no gas; the spender can later submit it and move the approved tokens, so no transaction preview ever appears
  - E7 +0.09 — Raw typed data shows bare addresses and integers in base units; an unlimited allowance appears as a 78-digit number
  - X2 -0.05 — Users can expand the raw data and read the permit themselves

**Why this conclusion and not the alternative (contrast).**
- C1 (0.90) rather than objection X1 (0.10) against C1: it is answered by E4.
- C2 (0.95) rather than objection X2 (0.05) against C2: it is answered by E7.

**Smallest change that would flip it (counterfactual).**
- C1 would no longer be accepted if E3 falls below 0.50 (now 0.95; a change of 0.45).
- C1 would no longer be accepted if E1 falls below 0.50 (now 1.00; a change of 0.50).
- C1 would no longer be accepted if E2 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if E5 falls below 0.50 (now 1.00; a change of 0.50).
- C2 would no longer be accepted if E6 falls below 0.50 (now 1.00; a change of 0.50).
<!-- END GENERATED: xai-blockchain-wallet-audit -->
