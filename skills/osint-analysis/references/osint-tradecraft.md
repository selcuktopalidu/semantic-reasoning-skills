# OSINT tradecraft

## Contents
1. Grading sources and information
2. Expressing likelihood and confidence
3. Analysis of Competing Hypotheses
4. Provenance record
5. Verification checklists
6. Geolocation and chronolocation
7. Circular reporting and coordinated behaviour
8. Ethics and legality checklist
9. Report template
10. Graph pattern

## 1. Grading sources and information (Admiralty / NATO system)

| source reliability | | information credibility | |
|---|---|---|---|
| A | completely reliable | 1 | confirmed by other independent sources |
| B | usually reliable | 2 | probably true |
| C | fairly reliable | 3 | possibly true |
| D | not usually reliable | 4 | doubtful |
| E | unreliable | 5 | improbable |
| F | reliability cannot be judged | 6 | truth cannot be judged |

The two scales are independent: a reliable source can pass on a doubtful report (B4), and an unknown source can provide something confirmed elsewhere (F1). In the graph, keep the grade in `tags` and turn it into a confidence only with a stated mapping.

## 2. Expressing likelihood and confidence (ICD 203)

| term | probability |
|---|---|
| almost no chance | 1–5 % |
| very unlikely | 5–20 % |
| unlikely | 20–45 % |
| roughly even chance | 45–55 % |
| likely | 55–80 % |
| very likely | 80–95 % |
| almost certain | 95–99 % |

Likelihood is about the event; confidence (high, moderate, low) is about the basis of the judgment: the quality, quantity, independence and consistency of sources and how much rests on assumptions. Say both. Avoid mixing scales in one report.

## 3. Analysis of Competing Hypotheses (Heuer)

1. Identify the possible hypotheses, with people of different views if possible; include deception and "the item is not what it claims to be".
2. List the significant evidence and arguments, including absent evidence that should exist under a hypothesis.
3. Build a matrix with hypotheses across and evidence down; mark each cell consistent, inconsistent or not applicable; judge diagnosticity (evidence consistent with every hypothesis has no diagnostic value).
4. Refine the matrix: reword or merge hypotheses, drop non-diagnostic items.
5. Draw tentative conclusions by trying to refute each hypothesis; the most likely is the one with the least inconsistent evidence, not the one with the most consistent evidence.
6. Analyse how sensitive the conclusion is to a few critical items; check whether they could be wrong or deceptive.
7. Report the relative likelihood of all hypotheses, not only the winner.
8. Identify milestones and indicators that would show events taking a different course.

In the graph each hypothesis is in one `group` with a prior; each evidence item gets a `likelihood` under every hypothesis (how probable this item would be if that hypothesis were true). The posterior then follows, and the ratio of likelihoods between two hypotheses is the item's diagnosticity.

## 4. Provenance record

For every item: identifier; URL or physical location; platform and account (public accounts only, with relevance stated); event time, posting time, capture time (with time zones); archived copy URL; cryptographic hash of downloaded media; capture method and tool; language; who collected it; chain of custody for anything that may become evidence.

## 5. Verification checklists

**Image.** Reverse search on several engines and crop variants; earliest appearance; metadata if present (often stripped by platforms); compression history and signs of editing (inconsistent lighting, cloned regions, warped edges); signage, licence plates, uniforms, vegetation, architecture; consistency with the claimed place and time; checks for synthetic images (anatomy, text rendering, repeated textures, impossible reflections), keeping in mind that these signs fade as generators improve.

**Video.** Key frames to reverse search; uploader history; audio (language, accents, ambient sound, gunfire acoustics only with expert caution); motion and shadows across frames; cuts and edits; original resolution versus re-uploads.

**Account.** Creation date, name history, posting rhythm, language, network of followers and interactions, previous reliability, signs of automation or impersonation.

**Document.** Issuer, format, templates, signatures and stamps, fonts and metadata, internal consistency of dates and numbers, comparison with authentic exemplars.

**Website.** Registration records where available, archived history, hosting, links in and out, ownership of the organisation behind it.

## 6. Geolocation and chronolocation

Geolocation: list distinctive, persistent features (skylines, mountain profiles, road junctions, utility poles, shop signs, religious buildings) and search for them in maps, street-level imagery and satellite imagery; confirm with at least two independent features and the relative positions between them; record the coordinates and the viewing direction.

Chronolocation: shadow direction gives the sun's azimuth and shadow length (relative to object height) gives its elevation; with the location and date, sun-position tables or calculators give the time of day, or with location and time, the date range. Combine with weather archives (cloud, rain, snow), daylight, seasonal vegetation, and datable events (construction stages, posters, vehicles).

## 7. Circular reporting and coordinated behaviour

Circular reporting: many outlets citing each other or one unnamed original; trace citations back to the first source and count independent lines of evidence, not articles. Coordinated inauthentic behaviour indicators: clusters of accounts created at the same time, synchronised posting, identical or near-identical text, shared images with identical crops, amplification networks with few organic interactions. Each indicator is weak alone; benign explanations (a news event, a shared template, a fan community) are rival hypotheses.

## 8. Ethics and legality checklist

Legitimate purpose stated; proportionality of collection; no targeting of private individuals; data minimisation and secure storage; lawful access only; respect for platforms' rules where they protect people; protection of sources, victims and bystanders (blur faces where publication could endanger them); attention to trauma when handling graphic material; transparency about methods; corrections when wrong. The Berkeley Protocol on Digital Open Source Investigations (2022) sets out professional, methodological and ethical principles for this work.

## 9. Report template

Bottom line up front (judgment with estimative term and confidence); key judgments; how the conclusion was reached (main evidence, graded and linked, with archives); alternatives considered and why they are less likely; gaps and assumptions; indicators to watch; date and time of the assessment.

## 10. Graph pattern

Requirement (question) → sources (graded) and items (evidence with provenance, `derived_from` edges between copies) → verification steps (geolocation, chronolocation, first-appearance search, each a step with its `why`) → ACH hypothesis group with priors → evidence edges with likelihoods → posteriors → judgment (conclusion) with estimative language and confidence → gaps and indicators.
