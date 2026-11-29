# From text to graph

Most reasoning starts from text: a question, a contract, a patient history, an annual report, a news post, a rulebook, a code comment. Errors made while reading propagate through everything after it, so the extraction step deserves the same rigour as the logic.

## Contents
1. The extraction pass
2. Signals worth catching
3. Ambiguity
4. Attribution and evidentiality
5. Faithfulness checks
6. Language notes

## 1. The extraction pass

1. **Segment** the text into atomic propositions: one subject, one predicate, one time. Split coordinated clauses; keep the conditions of a rule together with the rule.
2. **Resolve reference.** Replace pronouns and descriptions ("the latter", "the company", "he") with the entity they denote. Create `entity` nodes for parties, objects and systems that several propositions mention.
3. **Normalise.** Dates to ISO 8601 (resolve "last Tuesday" against a stated reference date, or flag it), amounts with units (SI) and currencies (ISO 4217, with the date of any exchange rate), names to one canonical form with aliases.
4. **Extract relations** as subject–predicate–object triples where the structure matters (owns, signed, prescribed, calls, reported), using `relates` edges with a `label`.
5. **Classify** each proposition: fact, evidence, rule, definition, assumption, claim, question. A statement in a source is evidence that something is so; it becomes a fact only when you have reason to accept it.
6. **Anchor**: keep the exact span in `quote` for anything taken from a document.

## 2. Signals worth catching

- **Argument markers.** Premise: because, since, given that, as, for. Conclusion: therefore, thus, hence, so, consequently, it follows. Contrast: however, but, although, nevertheless — often the start of an objection.
- **Conditionals.** if, only if, unless (= if not), provided that, in case, except where. "Only if" reverses the arrow of "if".
- **Modality.** Deontic: must, shall, is required to, may, is entitled to, must not. Epistemic: might, could, probably, likely, appears, suggests. Deontic modality goes into rule nodes; epistemic modality becomes confidence.
- **Negation and its scope.** not, no, never, without, fail to, lack; "not all" ≠ "all … not".
- **Quantifiers and generics.** all, every, any, most, many, some, few, none, numbers, and bare plurals ("Directors owe duties") that may tolerate exceptions.
- **Time.** before, after, within, no later than, until, from … to, durations, deadlines, and the reference time of every tense.
- **Vague terms.** reasonable, material, significant, substantial, promptly, adequate, high, elevated, mild, frequent, likely. Each needs a definition node or an explicit judgement.
- **Hedges and boosters.** "clearly", "undoubtedly", "it is well known" signal a claim the author did not support; they are not evidence.

## 3. Ambiguity

Lexical (a word with several senses), syntactic (attachment: "the officer saw the man with the binoculars"), scope (quantifiers and negation), referential (which "it"), and pragmatic (implicature, irony). When an ambiguity matters to the answer, write each reading as its own `hypothesis` (one group), say which the context favours and why, and, if nothing decides, answer for each reading or ask.

## 4. Attribution and evidentiality

Keep who-said-it with what-was-said. "The seller claims the goods were delivered" is evidence of a claim by the seller, not the fact of delivery. Reported speech, allegations, quotes from social media and statements in pleadings stay attributed (`source` field, `derived_from` edges) until corroborated. Independent corroboration raises confidence; copies of one origin do not.

## 5. Faithfulness checks

Before reasoning further, check that:

- no node says more than its `quote` (no added numbers, causes, intentions or dates);
- every number, date and name was copied exactly;
- every pronoun and abbreviation was resolved;
- every vague term and every reported claim is flagged;
- nothing in the conclusion depends on a sentence that was misread (re-read the critical premises in the source).

## 6. Language notes

- Answer in the user's language and keep the original wording of key terms in `quote`, especially for legal and religious texts where the translation itself is an interpretation.
- **Turkish**: the past suffix -DI reports a directly known event, while -mIş usually marks hearsay or inference ("gelmiş": "he apparently / reportedly came"); treat -mIş statements as reported, with lower confidence. Negation is the verbal suffix -mA- ("gelmedi"). In legal Turkish "-mek zorundadır" and "-mekle yükümlüdür" express obligation, "-ebilir" is ambiguous between permission and possibility, and "ancak", "fakat", "ama" introduce exceptions or contrasts.
- **Arabic and fiqh terminology**: wājib, mandūb, mubāḥ, makrūh and ḥarām are graded deontic categories; ṣaḥīḥ, fāsid and bāṭil are validity categories. Keep the two scales in separate nodes.
- **Legal English**: "shall" usually means "must"; "may" grants a permission or a discretion; "including" introduces a non-exhaustive list; "and/or" should be resolved explicitly.
