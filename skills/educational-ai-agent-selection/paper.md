# Learning That Lasts: An Explainable Skill for Selecting Educational AI Agents

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-23 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Schools and universities are choosing AI tutors, teaching assistants and learning companions faster than evidence about them accumulates. Vendors report engagement, satisfaction and scores achieved while the tool is helping; none of these is learning. Randomised trials now show that the same underlying model can help or harm learning depending on how the tutor is designed. This report presents an open Agent Skill for selecting educational AI agents that starts from a definition of educational value, learning that the learner can show without the agent and that lasts. It then applies pass-or-fail gates for data protection, child safety, prohibited uses, accessibility and institutional rules before any ranking. Published studies reach the local decision through analogy steps whose strength reflects how closely the candidate's design and setting match what was studied. Remaining candidates are ranked by weighted criteria with a sensitivity check, and the decision ends in a randomised pilot with a delayed test. In the worked case, a school district chooses between a general chat assistant that students like, a hint-based tutor, and a third agent that fails the data-protection gate; the graph explains why the tutor students liked least is the one to pilot.

**Keywords:** educational technology; AI tutors; generative AI; learning outcomes; procurement; data protection; EU AI Act; multi-criteria decision making; explainable AI; large language models

---

## 1. Introduction

The question a school asks when it chooses an AI agent is simple: will students learn more? The evidence it is offered usually answers other questions. Students used the tool for so many minutes; they rated it highly; they solved more problems with it than without. These are measures of engagement, satisfaction and assisted performance, and each can rise while learning falls.

The distinction between performance during practice and learning that persists is one of the most robust findings of the psychology of learning (Soderstrom & Bjork, 2015). Conditions that make practice easier often make learning worse, and conditions that make practice harder, the desirable difficulties, often make it better (Bjork, 1994). A tool that solves problems for students is, in this sense, the easiest condition of all. Recent field evidence shows the consequence directly. In a randomised trial with nearly a thousand Turkish high-school mathematics students, an unrestricted GPT-4 assistant raised scores during assisted practice, but students who had used it did worse once access was removed; a version with teacher-designed safeguards raised practice scores further and largely avoided that harm (Bastani et al., 2025).

The skill described here is built around that finding. It writes the definition of educational value into the graph before any candidate is compared, applies legal and safety requirements as gates rather than as criteria, treats published evidence as evidence about a design in a setting, and ends in a pilot that measures what the definition says. It uses the graph format and checker of the collection (Topal, 2026a) and the decision methods shared with the other management skills.

## 2. What the evidence says, and how far it travels

The benchmark for tutoring is old. Bloom (1984) reported that students tutored one to one performed about two standard deviations better than students taught conventionally, and posed the problem of finding group methods as effective. Later reviews tempered the figure. VanLehn (2011) found effect sizes of about 0.79 for human tutoring and 0.76 for step-based intelligent tutoring systems in controlled comparisons, so that well-designed systems came close to human tutors. A meta-analysis of intelligent tutoring found substantial average gains over conventional teaching (Kulik & Fletcher, 2016).

Generative AI has reopened the question, and the early trials point to design. Besides the Turkish high-school trial, a randomised trial in a university physics course found that students learned more, in less time, with an AI tutor built on research-based pedagogy than in an active-learning class session (Kestin et al., 2025). That tutor kept its responses brief, asked students to attempt problems first and worked from solutions supplied in advance to avoid errors. The features that distinguish the helpful tutors from the harmful assistant are the same in both studies: the student does the thinking, and the tool supports it.

None of these studies tested the products a school is likely to be offered. The skill therefore treats a published effect as evidence about a design in a setting and carries it to a candidate by analogy. The strength of the analogy step records how closely the candidate shares the design features that produced the effect, and how similar the learners, subject, language and setting are. Differences become undercutters. This prevents both of the usual errors: dismissing evidence because it concerned a different product, and transferring it wholesale to a product that does not share the features that mattered.

## 3. Gates before scores

Some requirements cannot be traded against learning gains, and the skill applies them as gates. An agent that fails a gate is not ranked, whatever its scores, until it passes.

Data protection comes first. A tool that processes learners' personal data needs a lawful basis for processing and for any transfer abroad, a data-processing agreement, data minimisation and limits on retention, and no use of learners' data to train the vendor's models without a basis. The rules differ by jurisdiction: the GDPR in the European Union, with particular protection for children; the Personal Data Protection Law No. 6698 (KVKK) in Turkey; and in the United States the Family Educational Rights and Privacy Act and the Children's Online Privacy Protection Act. Child safety is the second gate: age-appropriate filtering, no manipulative design, and a route to report harmful output. The third concerns prohibited and high-risk uses. Under the EU Artificial Intelligence Act, inferring the emotions of students in educational institutions is prohibited except for medical or safety reasons (Art. 5(1)(f)), and systems used to decide admission, evaluate learning outcomes, assess the appropriate level of education or monitor students during tests are classified as high-risk (Annex III, point 3), with obligations for providers and for the schools that deploy them. Accessibility, the language of instruction and the institution's own procurement and ethics rules complete the gates. UNESCO's guidance on generative AI in education sets out a broader human-centred framework for such decisions (UNESCO, 2023).

## 4. Criteria, tests and pilots

Candidates that pass the gates are compared on weighted criteria agreed with teachers: the evidence of learning for the candidate's design, its pedagogical design, its accuracy on the curriculum, the control it gives teachers, equity and access, cost, and student acceptance. Accuracy is tested locally, on a sample of curriculum items with known answers, because general benchmarks say little about a particular syllabus in a particular language. The weights are an assumption node, and a sensitivity check reports how far they would have to move to change the ranking.

The decision ends in a pilot designed to measure what the definition of value names. Classes are randomised where possible, the outcome is an unassisted test, and a second test some weeks later measures retention. Governance continues after adoption: teachers review samples of transcripts, a named person is responsible for the data, and families can opt out.

## 5. A worked case

A school district wants an AI agent for secondary-school mathematics and has three hypothetical candidates. Agent A is a general chat assistant that gives complete solutions on request. Agent B asks students to try first, gives graded hints and checks their work against teacher-written solutions. Agent C works only in English, stores data outside the country and offers no data-processing agreement. In trial sessions, students liked A best. Table 1 sets out the gates and the scores the teacher panel agreed.

**Table 1.** Gates and weighted criteria for the three agents. Scores are on a 0–1 scale; accuracy draws on a local test of 200 curriculum items, on which A erred on 6 % and B on 2 %.

| | weight | Agent A | Agent B | Agent C |
|---|---|---|---|---|
| gate: data protection | pass or fail | agreement offered | agreement offered | fails as offered |
| evidence of learning for the design | 0.25 | 0.20 | 0.70 | not ranked |
| pedagogical design | 0.20 | 0.20 | 0.90 | |
| accuracy on the curriculum | 0.15 | 0.70 | 0.90 | |
| teacher control | 0.12 | 0.30 | 0.80 | |
| equity and access | 0.10 | 0.60 | 0.80 | |
| cost | 0.08 | 0.80 | 0.60 | |
| student acceptance | 0.10 | 0.95 | 0.70 | |
| weighted score | | 0.450 | 0.784 | |

Agent C is removed at the gate by a subsumption step: it would process pupils' data abroad without the agreement the law requires. The evidence scores for A and B come from analogy steps. A gives answers as freely as the unrestricted assistant in the Turkish trial, in a closely similar setting, so the graph concludes with strength 0.75 that A is likely to lift practice scores while harming unassisted learning. B shares the try-first, hint-based design of the tutors that helped in both trials, though neither tested B itself, so the corresponding step has strength 0.70.

The weighted sum ranks B well ahead, 0.784 against 0.450. The sensitivity check asks how much weight student acceptance would need, with the other weights scaled down in proportion, before A caught up. The answer is just over 0.61, which would amount to choosing the tool students like over the tool that teaches. Two objections are answered by different nodes. That students preferred A is true, and it is answered by the definition of value, which does not count preference as learning. That C's vendor cites the strongest published evidence is answered by the gate: evidence cannot buy a way past a legal requirement. Table 2 gives the checker's verdict.

**Table 2.** Support and grounded status of the recommendation, generated from `examples/graphs/educational-ai-agent-selection.json`.

<!-- BEGIN GENERATED: check-educational-ai-agent-selection -->
| conclusion | supported to degree | grounded status |
|---|---|---|
| C1: Pilot Agent B with a randomised design; exclude Agent A; reconsider Agent C only if it offers a data-processing agreement and lawful transfer safeguards | 0.70 | IN |
<!-- END GENERATED: check-educational-ai-agent-selection -->

The recommendation is to pilot B in a randomised design, sixteen classes for eight weeks with half using B, an unassisted test at the end and another four weeks later, and to leave A out; C can be reconsidered if its vendor offers a data-processing agreement and lawful transfer safeguards. Its support of 0.70 comes from the analogy for B. No study has yet tested this kind of tutor in the district's language, curriculum and age group, which is why the answer is a pilot and not a purchase.

## 6. Discussion

The worked case turns on a conflict that schools will meet repeatedly: the tool students like best may be the one that teaches them least. The skill does not settle that conflict by fiat. It settles it by asking the institution to state, before the comparison, what it means by educational value, and then holding every later step to that definition. A district that genuinely valued engagement above learning could say so, and the graph would show the consequence. What the graph prevents is the quiet substitution of one measure for the other.

The separation of gates from criteria matters for a similar reason. When legal requirements are entered as criteria with weights, a candidate can compensate for failing them with high scores elsewhere, which is exactly what the law does not allow. Gates make the order of reasoning explicit: first whether a tool may be used, then whether it should be.

Finally, the analogy steps give published evidence its proper weight. The trials discussed here are strong evidence about designs, and weak evidence about any particular product. Recording that distinction as a strength, and the remaining uncertainty as a gap closed by a pilot, makes the selection decision an experiment that can be checked rather than a purchase that is defended.

## 7. Limitations

The skill gives no legal advice, and the rules on data protection and AI change and differ by jurisdiction; the text in force must be checked, including the dates from which particular obligations apply. The worked case is hypothetical, and its scores, weights and analogy strengths are judgements made for illustration. The evidence base on generative AI tutors is young and growing quickly, and the reference files will need updating as it does. Learning outcomes take time to measure, and short pilots can miss effects on motivation, equity or long-term retention. The skill has not been evaluated empirically. Natural evaluations would compare the skill's recommendations with the results of the pilots it proposes, and would test whether procurement teams using it attend more to learning outcomes than teams using conventional evaluation forms.

## 8. Conclusion

An AI agent is educationally valuable if students learn more with it than without it, in a way that lasts. A skill that writes that definition down first, applies the law as a gate, transfers published evidence by explicit analogy and ends in a pilot that measures unassisted learning gives schools a way to choose that they can explain to teachers, parents and themselves.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/educational-ai-agent-selection`; worked case in `examples/educational-ai-agent-selection.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), e2422633122.

Bjork, R. A. (1994). Memory and metamemory considerations in the training of human beings. In J. Metcalfe & A. P. Shimamura (Eds.), *Metacognition: Knowing about Knowing* (pp. 185–205). MIT Press.

Bloom, B. S. (1984). The 2 sigma problem: The search for methods of group instruction as effective as one-to-one tutoring. *Educational Researcher, 13*(6), 4–16.

Children's Online Privacy Protection Act, 15 U.S.C. §§ 6501–6506.

Family Educational Rights and Privacy Act, 20 U.S.C. § 1232g.

Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning: An RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports, 15*, 17458.

Kişisel Verilerin Korunması Kanunu (Personal Data Protection Law), Law No. 6698 of 24 March 2016.

Kulik, J. A., & Fletcher, J. D. (2016). Effectiveness of intelligent tutoring systems: A meta-analytic review. *Review of Educational Research, 86*(1), 42–78.

Regulation (EU) 2016/679 (General Data Protection Regulation).

Regulation (EU) 2024/1689 (Artificial Intelligence Act), Art. 5(1)(f) and Annex III, point 3.

Soderstrom, N. C., & Bjork, R. A. (2015). Learning versus performance: An integrative review. *Perspectives on Psychological Science, 10*(2), 176–199.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

UNESCO (2023). *Guidance for Generative AI in Education and Research* (F. Miao & W. Holmes). UNESCO.

VanLehn, K. (2011). The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems. *Educational Psychologist, 46*(4), 197–221.

## How to cite

```bibtex
@techreport{topal2026eduai,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Learning That Lasts: An Explainable Skill for Selecting Educational {AI} Agents},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-23},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
