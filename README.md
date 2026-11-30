# Semantic Reasoning Skills

**Open-source Agent Skills that make AI assistants reason with the rigour of mathematical logic, NLP, causal inference and fuzzy logic, and explain every conclusion as a checkable semantic graph.**

[![CI](https://github.com/selcuktopalidu/semantic-reasoning-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/selcuktopalidu/semantic-reasoning-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[Türkçe özet](README.tr.md)

Ask an assistant a hard question and you usually get a fluent paragraph. These skills make it show its work instead: the facts and rules it used, each inference step and *why* that step is warranted, the objections it considered and how they were answered, where the uncertainty sits (a vague term, a doubtful fact, a weak step), which premises carried the conclusion, why the main alternative lost, and the smallest change that would flip the answer. The result is an explanation in the sense of explainable AI (XAI), tied to a graph that anyone can inspect and that a small, dependency-free tool can check.

The skills follow the open [Agent Skills](https://agentskills.io) format, so they work in Claude, ChatGPT, Codex, GitHub Copilot, Cursor, Gemini CLI and other compatible tools, and the repository also ships copy-and-paste versions for assistants without skill support.

## The skills

| skill | for | example | paper |
|---|---|---|---|
| [`semantic-reasoning-graph`](skills/semantic-reasoning-graph/SKILL.md) | any question that deserves careful reasoning: arguments, fact checks, decisions, causal claims | [ice cream and drownings](examples/semantic-reasoning-graph.md) | [framework paper](skills/semantic-reasoning-graph/paper.md) |
| [`legal-reasoning`](skills/legal-reasoning/SKILL.md) | statutes, contracts, cases, administrative-law review, legal memos | [withdrawal from an engraved-watch purchase](examples/legal-reasoning.md) | [paper](skills/legal-reasoning/paper.md) |
| [`medical-reasoning`](skills/medical-reasoning/SKILL.md) | symptoms, test results, differential diagnosis, evidence appraisal | [a positive screening test](examples/medical-reasoning.md) | [paper](skills/medical-reasoning/paper.md) |
| [`financial-reasoning`](skills/financial-reasoning/SKILL.md) | statements, ratios, earnings quality, valuation, risk, decisions | [earnings that do not turn into cash](examples/financial-reasoning.md) | [paper](skills/financial-reasoning/paper.md) |
| [`islamic-finance-reasoning`](skills/islamic-finance-reasoning/SKILL.md) | Sharia-compliance analysis of contracts, products, sukuk, screening, zakat | [a "murabaha" without ownership](examples/islamic-finance-reasoning.md) | [paper](skills/islamic-finance-reasoning/paper.md) |
| [`proof-and-problem-solving`](skills/proof-and-problem-solving/SKILL.md) | mathematical proofs, exam and olympiad problems, science problems | [√2 is irrational](examples/proof-and-problem-solving.md) | [paper](skills/proof-and-problem-solving/paper.md) |
| [`game-logic-workflow-audit`](skills/game-logic-workflow-audit/SKILL.md) | soft-locks, deadlocks and exploits in games; soundness of workflows | [a level the player can get stuck in](examples/game-logic-workflow-audit.md) | [paper](skills/game-logic-workflow-audit/paper.md) |
| [`code-audit`](skills/code-audit/SKILL.md) | code and security review with evidence, tests and fixes | [an SQL injection](examples/code-audit.md) | [paper](skills/code-audit/paper.md) |
| [`osint-analysis`](skills/osint-analysis/SKILL.md) | verifying claims, photos and videos; competing hypotheses; provenance | [a recycled flood photo](examples/osint-analysis.md) | [paper](skills/osint-analysis/paper.md) |
| [`rwa-smart-contract-audit`](skills/rwa-smart-contract-audit/SKILL.md) | tokenized funds, bonds and other real-world assets: on-chain controls against off-chain rights | [a holder rule that `transferFrom` bypasses](examples/rwa-smart-contract-audit.md) | [paper](skills/rwa-smart-contract-audit/paper.md) |
| [`stablecoin-audit`](skills/stablecoin-audit/SKILL.md) | reserves, eligible coverage, issuance invariants, peg and run risk | [101 % backed and still short](examples/stablecoin-audit.md) | [paper](skills/stablecoin-audit/paper.md) |
| [`blockchain-wallet-audit`](skills/blockchain-wallet-audit/SKILL.md) | key generation, storage, what you see is what you sign, multisig and recovery | [a seed from `Math.random`](examples/blockchain-wallet-audit.md) | [paper](skills/blockchain-wallet-audit/paper.md) |
| [`tokenomics-audit`](skills/tokenomics-audit/SKILL.md) | supply, unlocks, real yield and dilution, incentives, code against documents | [a 40 % yield that is mostly dilution](examples/tokenomics-audit.md) | [paper](skills/tokenomics-audit/paper.md) |
| [`islamic-smart-contract-audit`](skills/islamic-smart-contract-audit/SKILL.md) | Sharia compliance of smart contracts: riba, gharar and maysir in code, substance over form, governance | [a "mudaraba" vault that pays a fixed 8 %](examples/islamic-smart-contract-audit.md) | [paper](skills/islamic-smart-contract-audit/paper.md) |
| [`public-law-reasoning`](skills/public-law-reasoning/SKILL.md) | constitutional and human-rights questions: limitation clauses, proportionality, balancing, emergencies | [a blanket ban on demonstrations near hospitals](examples/public-law-reasoning.md) | [paper](skills/public-law-reasoning/paper.md) |
| [`administrative-law-reasoning`](skills/administrative-law-reasoning/SKILL.md) | review of administrative acts: the five elements, discretion, annulment, stay of execution, deadlines | [a deregistration that counted frozen semesters](examples/administrative-law-reasoning.md) | [paper](skills/administrative-law-reasoning/paper.md) |
| [`hospital-management`](skills/hospital-management/SKILL.md) | beds, staffing and patient flow as queues; quality, safety and the evaluation of change | [four more beds, or half a day off every stay?](examples/hospital-management.md) | [paper](skills/hospital-management/paper.md) |
| [`university-management`](skills/university-management/SKILL.md) | indicators and incentives, research assessment, teaching quality, governance | [a cash bonus for each Q1 article](examples/university-management.md) | [paper](skills/university-management/paper.md) |
| [`startup-management`](skills/startup-management/SKILL.md) | runway, unit economics by segment, cohorts, experiments, pivot or persevere | [two segments and twelve months of runway](examples/startup-management.md) | [paper](skills/startup-management/paper.md) |
| [`bank-personnel-management`](skills/bank-personnel-management/SKILL.md) | sales incentives and conduct risk, remuneration rules, workforce planning, fairness, people controls | [a sales bonus worth up to 60 % of pay](examples/bank-personnel-management.md) | [paper](skills/bank-personnel-management/paper.md) |
| [`swot-analysis`](skills/swot-analysis/SKILL.md) | SWOT with evidence: the classification test, TOWS strategies, weighted choice with sensitivity | [turning a SWOT into a decision](examples/swot-analysis.md) | [paper](skills/swot-analysis/paper.md) |
| [`persona-analysis`](skills/persona-analysis/SKILL.md) | evidence-bound personas: interviews, fuzzy clustering, persona size and coverage | [three personas, checked against the data](examples/persona-analysis.md) | [paper](skills/persona-analysis/paper.md) |
| [`educational-ai-agent-selection`](skills/educational-ai-agent-selection/SKILL.md) | choosing AI tutors and assistants for learning: gates, evidence by analogy, criteria, pilots | [an AI tutor that teaches rather than answers](examples/educational-ai-agent-selection.md) | [paper](skills/educational-ai-agent-selection/paper.md) |

Every skill is self-contained: it carries the shared method files (graph specification, formal logic, fuzzy logic, causal reasoning, text-to-graph extraction), its own domain reference and the checker script. The five blockchain audits also share a smart-contract security reference, the general code-audit checklists and the model checker; the two Islamic finance skills share one reference on rulings and screening; the three law skills share a reference on legal method; and the seven management skills share one on evidence, measures and gaming, causal evaluation, queues, decision analysis, and people and data.

## What an answer looks like

Every substantive answer has three parts: the **answer** with a calibrated confidence, the **reasoning graph**, and **how and why** the conclusion was reached. Here is the graph for the legal example (a consumer who wants to return a watch engraved with her initials); μ is a fuzzy truth degree, p a probability and v the support the graph gives a node:

<!-- BEGIN GENERATED: mermaid-legal-reasoning -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Can she withdraw from the contract<br/>without giving a reason?"}
    R1[["<b>R1</b> A consumer may withdraw from a<br/>distance contract within 14 days<br/>without giving any reason"]]
    R2[["<b>R2</b> For sales contracts the period<br/>runs from the day the consumer<br/>acquires physical possession of<br/>the goods"]]
    R3[["<b>R3</b> The right of withdrawal does not<br/>apply to goods made to the<br/>consumer's specifications or<br/>clearly personalised"]]
    D1[\"<b>D1</b> Clearly personalised: μ = 1 for<br/>goods altered at the buyer's<br/>individual request so that they<br/>cannot be resold as they are …"\]
    F1["<b>F1</b> The watch was bought from a trader<br/>through an online shop (a distance<br/>contract)<br/><i>p 0.95</i>"]
    F2["<b>F2</b> The buyer acted for private<br/>purposes (a consumer)<br/><i>p 0.90</i>"]
    F3["<b>F3</b> She received the watch 10 days ago<br/><i>p 0.95</i>"]
    F4["<b>F4</b> The watch was engraved with her<br/>initials at her request<br/><i>p 0.95</i>"]
    I1(("Sub · v 0.95"))
    K1("<b>K1</b> She is within the 14-day<br/>withdrawal period<br/><i>v 0.95</i>")
    I2(("DMP · s 0.95 · v 0.10"))
    K2("<b>K2</b> She has a statutory right to<br/>withdraw<br/><i>v 0.10</i>")
    I3(("Sub · s 0.90 · v 0.90"))
    K3("<b>K3</b> The engraved watch is clearly<br/>personalised<br/><i>v 0.90</i>")
    I4(("MP · v 0.90"))
    X1[/"<b>X1</b> Art. 16(c) excludes the right for<br/>this watch<br/><i>v 0.90</i>"\]
    I5(("MP · v 0.90"))
    C1(["<b>C1</b> She cannot rely on the statutory<br/>right of withdrawal for the<br/>engraved watch<br/><i>v 0.90</i>"])
    G1("<b>G1</b> ? Is the watch defective? Remedies<br/>for lack of conformity apply<br/>independently of withdrawal<br/>(Directive (EU) 2019/771)")
    G2("<b>G2</b> ? The national provision<br/>transposing art. 16(c) and the<br/>seller's own return policy, which<br/>may be more generous")
    T1[\"<b>T1</b> Check the seller's return policy<br/>and, if the watch is faulty, claim<br/>repair or replacement"/]
    R2 --> I1
    F3 --> I1
    I1 ==> K1
    R1 --> I2
    F1 --> I2
    F2 --> I2
    K1 --> I2
    I2 ==> K2
    F4 --> I3
    D1 --> I3
    I3 ==> K3
    R3 --> I4
    K3 --> I4
    I4 ==> X1
    X1 -.->|undercuts| I2
    X1 --> I5
    I5 ==> C1
    C1 -.-|contradicts| K2
    G1 -->|separate remedy| C1
    G2 -->|could widen her options| C1
    T1 -->|next step| C1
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
    class R1,R2,R3 rule
    class D1 definition
    class F1,F2,F3,F4 fact
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3 claim
    class X1 objection
    class C1 conclusion
    class G1,G2 gap
    class T1 action
    linkStyle 14,17 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-legal-reasoning -->

The general 14-day right applies on its face (I2), but the exception for clearly personalised goods undercuts it (X1), so the conclusion is that she cannot rely on the statutory right; the explanation then names the one fact the conclusion rests on (the engraving at her request) and how far it would have to weaken before the answer changes. [Read the full example.](examples/legal-reasoning.md)

## Install

Download a skill's zip from [`dist/`](dist), or the whole repository.

**Claude (web, desktop and mobile apps).** Make sure code execution is enabled in *Settings › Capabilities*, then open *Customize › Skills*, choose **+**, *Create skill*, *Upload a skill*, and select for example `dist/legal-reasoning.zip`. Repeat for each skill you want.

**Claude Code.**

```
/plugin marketplace add selcuktopalidu/semantic-reasoning-skills
/plugin install semantic-reasoning-suite@semantic-reasoning-skills
```

or install a single skill, for example `/plugin install legal-reasoning@semantic-reasoning-skills`. You can also copy a folder from `skills/` into `~/.claude/skills/` (personal) or `.claude/skills/` (project).

**ChatGPT.** Where your plan offers Skills, open *Skills*, choose *Create* and *Upload from your computer*, and upload a zip from `dist/`.

**Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode and other Agent Skills clients.** The skills CLI installs into the right folder for each tool:

```
npx skills add selcuktopalidu/semantic-reasoning-skills              # choose skills interactively
npx skills add selcuktopalidu/semantic-reasoning-skills --skill legal-reasoning
```

With the GitHub CLI: `gh skill install selcuktopalidu/semantic-reasoning-skills legal-reasoning`.

**Any other assistant** (Custom GPTs, Gemini Gems, Microsoft Copilot agents, Le Chat agents, local models through Ollama or Open WebUI): use [`portable/`](portable). Each skill has an `instructions.md` under 8,000 characters for the instructions field and a `knowledge.md` to upload as a knowledge file; see [portable/README.md](portable/README.md).

**APIs.** The Claude API and the OpenAI API both let you upload custom skills; the folders in `skills/` and the zips in `dist/` are ready for that.

## The semantic reasoning graph

A graph has typed nodes (question, fact, evidence, definition, rule, assumption, hypothesis, claim, inference, objection, conclusion, gap, entity, action, source) and typed edges (premise, concludes, supports, attacks, undercuts, causes, correlates, evidence for and against, derived from and others). Vagueness and uncertainty are kept apart: `truth` is a fuzzy degree, `confidence` a probability, `strength` the reliability of a step. Values propagate with a t-norm and t-conorm (weakest link by default), hypotheses are updated with likelihood ratios, and a crisp labelling in the spirit of grounded semantics shows any objection left unanswered. The full specification is [shared/references/graph-spec.md](shared/references/graph-spec.md) and the JSON Schema is [shared/assets/srg.schema.json](shared/assets/srg.schema.json).

```
python skills/legal-reasoning/scripts/rgraph.py check graph.json     # errors, warnings, values
python skills/legal-reasoning/scripts/rgraph.py explain graph.json   # how and why, as Markdown
python skills/legal-reasoning/scripts/rgraph.py xai graph.json       # attribution, contrast, counterfactuals
python skills/legal-reasoning/scripts/rgraph.py render graph.json --format mermaid   # or dot, outline, graphml, turtle
python skills/game-logic-workflow-audit/scripts/model_audit.py level.json --srg audit.json
python skills/stablecoin-audit/scripts/model_audit.py examples/models/stablecoin-mint.json
```

Both scripts need only Python 3.8 or later and no other packages.

## Explainability

The explanation layer answers the three questions people ask about a conclusion: *how* (the steps and their methods), *why* (the warrant of each step, the premises that carried the conclusion as Shapley values over the graph, and why the strongest rival lost) and *what if* (the smallest change in a premise, or in a prior, that would flip the answer). All of it is computed from the graph, so the explanation can be checked against the argument it explains. The graph is an explicit reconstruction of the reasoning; it is not, and is not presented as, a record of the model's internal computation.

## Papers and citation

Each skill folder contains a paper describing its method, with a worked case computed by the tools in this repository: the [framework paper](skills/semantic-reasoning-graph/paper.md) and the papers on [legal](skills/legal-reasoning/paper.md), [medical](skills/medical-reasoning/paper.md), [financial](skills/financial-reasoning/paper.md), [Islamic finance](skills/islamic-finance-reasoning/paper.md), [proof](skills/proof-and-problem-solving/paper.md), [game and workflow](skills/game-logic-workflow-audit/paper.md), [code audit](skills/code-audit/paper.md) and [OSINT](skills/osint-analysis/paper.md) reasoning, and on auditing [tokenized real-world assets](skills/rwa-smart-contract-audit/paper.md), [stablecoins](skills/stablecoin-audit/paper.md), [wallets](skills/blockchain-wallet-audit/paper.md), [tokenomics](skills/tokenomics-audit/paper.md) and [Islamic smart contracts](skills/islamic-smart-contract-audit/paper.md), on [public-law](skills/public-law-reasoning/paper.md) and [administrative-law](skills/administrative-law-reasoning/paper.md) reasoning, and on management decisions in [hospitals](skills/hospital-management/paper.md), [universities](skills/university-management/paper.md), [start-ups](skills/startup-management/paper.md) and [bank personnel](skills/bank-personnel-management/paper.md), [SWOT analysis](skills/swot-analysis/paper.md), [persona analysis](skills/persona-analysis/paper.md) and [the selection of educational AI agents](skills/educational-ai-agent-selection/paper.md). If you use the skills or the graph format in research, please cite the framework paper:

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

GitHub's *Cite this repository* button uses [CITATION.cff](CITATION.cff). The repository includes `.zenodo.json`, so archiving a release on Zenodo gives it a DOI.

## Limits

The skills support reasoning; they do not replace a lawyer, a physician, a financial adviser, a Sharia board, an investigator or a professional security audit, nor the judgement of the people accountable for a management decision. Numbers in a graph are stated judgments that the reader can dispute, not measurements. A model check proves properties of a model, not of the system it was taken from. Every skill tells the assistant never to invent sources, citations or data and to mark what it could not verify.

## Repository layout

```
skills/<name>/        the skills: SKILL.md, paper.md, references/, scripts/, assets/
shared/               single source of the shared method files, group references (references-<group>/),
                      snippets, rgraph.py, model_audit.py and the schema
examples/             worked examples: graphs/*.json, models/*.json and an explained page per skill
portable/             generated instructions and knowledge files for assistants without skills
dist/                 generated zip per skill for upload
tools/build.py        syncs shared files, validates skills, renders examples, builds portable/ and dist/
tests/                unit tests for rgraph.py and model_audit.py
```

After editing `shared/` or a skill, run `python tools/build.py` and `python -m unittest discover -s tests`. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Author

**Prof. Dr. Selçuk Topal** · Matematik Bölümü · İzmir Demokrasi Üniversitesi — [LinkedIn](https://www.linkedin.com/in/selcuktopal80) · [ORCID 0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569)

Released under the [MIT License](LICENSE).
