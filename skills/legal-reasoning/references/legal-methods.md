# Legal methods

## Contents
1. Norm structure and formalisation
2. Interpretation
3. Hierarchy and conflicts of norms
4. Proof: burden and standards
5. Precedent and analogy
6. Argumentation schemes and their critical questions
7. Administrative-law review
8. Checklists: contract, tort, criminal, public law
9. Citation hygiene
10. Worked pattern

## 1. Norm structure and formalisation

A legal norm links conditions (the factual predicate: *Tatbestand*, *unsurlar*, elements) to a legal consequence (*Rechtsfolge*, *hüküm*). Write it so that every condition can be tested separately:

    ∀x ( Contract(x) ∧ Distance(x) ∧ Consumer(buyer(x)) ∧ days_since_delivery(x) ≤ 14 ∧ ¬Exception(x)
         → P(withdraw(buyer(x), x)) )

- Conditions are conjunctive unless the text says otherwise; alternatives ("or") become separate branches.
- Exceptions are not negated conditions to be proved by the claimant: they are defeaters, usually for the other side to raise and prove. Model them as objections that undercut the step applying the rule.
- Keep three things apart: the deontic status (obligatory O, permitted P, forbidden F), the legal effect (valid, void, voidable, liable, annulled), and the facts.
- Contrary-to-duty structure ("you must not cause damage; if you do, you must compensate") is a conditional obligation triggered by a violation, not a contradiction.
- Discretion ("may", "can", *takdir yetkisi*) gives a range of lawful outcomes; the question then becomes whether the discretion was exercised lawfully (purpose, proportionality, equal treatment, reasons).

## 2. Interpretation

Civil-law canon (Savigny and its successors): **grammatical** (ordinary and technical meaning of the words), **systematic** (the provision's place in the instrument and the legal order; consistency with higher norms), **historical** (legislative materials, the problem the rule addressed), **teleological** (the purpose of the norm, *ratio legis*). Constitution-conforming and EU-law-conforming interpretation where they apply. Gap filling by analogy (*analogia legis*, *analogia iuris*), argumentum a contrario, a fortiori (a maiore ad minus, a minore ad maius).

Common-law approaches: literal rule, golden rule (avoid absurdity), mischief rule, purposive approach; canons such as *ejusdem generis* (general words after a list take their colour from it), *noscitur a sociis*, *expressio unius est exclusio alterius*, the presumption against retroactivity, and the rule of lenity in criminal statutes.

Treat each reading as a hypothesis; the interpretive arguments are evidence for and against it. A reading that produces absurdity, conflicts with a higher norm or defeats the norm's evident purpose is weakened accordingly.

## 3. Hierarchy and conflicts of norms

Typical hierarchy: constitution; international treaties (their rank varies by system); statutes; executive regulations; by-laws and local rules; contracts and unilateral acts. Case law binds formally in common-law systems (stare decisis, vertical and horizontal) and carries persuasive or de facto weight elsewhere (in many civil-law systems the decisions of the high courts that unify case law bind lower courts).

Conflict rules:

- **lex superior**: the higher norm prevails;
- **lex specialis**: the more specific norm prevails within its scope;
- **lex posterior**: the later norm prevails between norms of the same rank;
- *lex posterior generalis non derogat legi priori speciali*: a later general norm does not by itself displace an earlier special one.

Examples of special priority rules: in Turkey, international agreements on fundamental rights and freedoms prevail over conflicting statutes (Constitution art. 90, last paragraph); in the EU, Union law has primacy over conflicting national law. Check the system's own rule before relying on a general principle.

Intertemporal questions: which version of the law applies to facts that straddle an amendment; transitional provisions; non-retroactivity of criminal law and the more favourable later law.

## 4. Proof: burden and standards

Burden: usually each party proves the facts its claim or defence rests on; exceptions and presumptions shift it. Record the burden per element as a `burden` role node.

Standards (as heuristics for the graph only; courts resist numerical thresholds and they must never appear in submissions):

| standard | where | heuristic reading |
|---|---|---|
| balance of probabilities / preponderance | civil cases in common-law systems | more likely than not (p above 0.5) |
| clear and convincing evidence | some civil matters in US law | substantially more likely than not |
| beyond reasonable doubt | criminal cases | no reasonable doubt remains (very high p) |
| full conviction of the judge (free evaluation of evidence) | many civil-law systems | judge personally convinced; practical certainty |
| prima facie / plausibility | interim relief, some administrative stages | credible on its face |

Presumptions (of innocence, of legality of administrative acts, of good faith) set the starting point; model them as defeasible rules with the rebuttal as an objection.

## 5. Precedent and analogy

From a precedent extract: the material facts, the question, the holding, the ratio decidendi (the reasoning necessary for the holding), and obiter dicta. To apply it: show that the material facts of the present case match; to distinguish it: show a relevant difference that the ratio depends on.

Analogy schema: source case S has features F₁…Fₙ and outcome O; target case T shares F₁…Fₖ; the shared features are the ones that justify O (the principle); no relevant difference defeats it; therefore O for T. Graph: source facts, target facts and the principle as premises of a `defeasible.analogy` step; each relevant difference undercuts the step.

## 6. Argumentation schemes (Walton) and critical questions

- **Expert opinion**: Is the source a real expert in this field? Is the statement within that field? Do other experts agree? Is the expert biased? Is the statement based on evidence?
- **Precedent**: Is the precedent binding or persuasive here? Are the material facts the same? Has it been overruled, limited or criticised?
- **Analogy**: Are the cases similar in the respects that matter? Is there a relevant difference? Is there a closer analogy pointing the other way?
- **Consequences**: How likely are the consequences? Are there side effects? Are consequences a legitimate consideration under this norm?
- **Verbal classification** ("X is a Y"): Does X meet the definition of Y? Is the definition contested? Is X a borderline case (then give a truth degree)?
- **Witness testimony**: Was the witness in a position to know? Is the account consistent and corroborated? Any motive to lie?

Every unanswered critical question is a possible objection node.

## 7. Administrative-law review

Turkish and French-influenced systems test an administrative act on five elements (İYUK art. 2: *yetki, şekil, sebep, konu, maksat*):

| element | question | typical defects |
|---|---|---|
| competence (yetki) | was this body, at this level, empowered to act? | lack of power, ultra vires, wrong tier, delegation without basis |
| form and procedure (şekil) | were the required procedures followed? | no hearing or right to defence, no reasons, missing consultation, wrong form |
| grounds (sebep) | did the factual and legal grounds exist and justify the act? | non-existent or misread facts, wrong legal qualification |
| subject matter (konu) | is the effect of the act lawful and possible? | effect not allowed by law, disproportionate effect |
| purpose (maksat) | was the act taken in the public interest and for the purpose of the power? | misuse of power (*détournement de pouvoir*), private or political motives |

Other systems: grounds of judicial review such as illegality, irrationality and procedural impropriety (English law), legitimate expectations, and in rights cases proportionality. Proportionality test: (1) a legitimate aim; (2) suitability — the measure can serve the aim; (3) necessity — no less restrictive measure would serve it equally well; (4) proportionality in the strict sense — the burden on the right is not excessive relative to the gain. Each stage is a premise; failure at any stage defeats the measure.

## 8. Checklists

**Contract.** Formation (offer, acceptance, consideration or cause, intention, capacity, form); validity (mistake, fraud, duress, illegality, unfair terms, consumer protection); content and interpretation; performance and breach (time, place, quality, conformity); excuses (force majeure, hardship, impossibility); remedies (performance, price reduction, termination, damages, interest); limitation periods; jurisdiction and choice of law.

**Tort / extra-contractual liability.** Act or omission; unlawfulness or breach of duty; fault (intent, negligence, its degree) or strict liability; damage; factual and legal causation; defences (consent, contributory fault, necessity); apportionment; limitation.

**Criminal.** Legality (no crime without law); in civil-law systems typicality (the definition of the offence), unlawfulness (justifications such as self-defence) and culpability (capacity, mistakes, excuses); in common-law terms actus reus and mens rea; attempt and participation; procedural guarantees and evidence exclusion. The defendant is presumed innocent; any doubt favours the accused.

**Public and constitutional law.** Legal basis; competence; procedure; fundamental rights engaged; limitation clause (prescribed by law, legitimate aim, necessary in a democratic society, proportionality); equality; remedies and deadlines.

## 9. Citation hygiene

- Cite the instrument and its number, the article and paragraph; for cases the court, date and number or the reporter citation.
- Check the version in force at the relevant date, later amendments, annulment by a constitutional court and transitional provisions.
- Quote statutory text exactly in `quote`; translations are marked as such.
- An authority you have not verified in this session gets `status: unverified` and the answer says so. Never fill a gap with a plausible-looking citation.

## 10. Worked pattern

Issue → norm (with citation) → elements → facts per element → subsumption steps → claim "the rule applies" → exceptions and defences as undercutters, each with the facts that answer it → conclusion per issue → overall conclusion → gaps (missing facts or documents) → actions (what to do next, who to consult, which deadline).
