# Selecting educational AI agents

Shared management methods (evidence, measures and gaming, causal evaluation, experiments, decision analysis, people and data) are in `references/management-methods.md`; fuzzy grading and fuzzy TOPSIS are in `references/fuzzy-logic.md`.

## Contents
1. What is being selected, and for whom
2. What counts as educational value
3. Evidence about AI tutors
4. Gates: requirements an agent must meet before it is ranked
5. Criteria for ranking
6. Testing an agent before buying it
7. Running a pilot
8. Governance after adoption
9. Graph pattern and checklist

## 1. What is being selected, and for whom

Educational AI agents include tutors that explain and give feedback, assistants for teachers (planning, marking, feedback), recommenders that choose the next activity or game, graders and proctoring tools, and chatbots for information. Fix the learners (age, level, language, special needs), the subject and curriculum, the setting (classroom, homework, self-study), who controls the agent (teacher, learner, institution) and the decision it supports.

## 2. What counts as educational value

Educational value is learning that the learner can show without the agent and that lasts: performance on an unassisted test after use, retention after a delay, and transfer to new problems. Engagement, time on task, satisfaction and performance while the agent is helping are not learning and can move in the opposite direction. Write this definition into the graph before comparing agents, because vendors usually report the other measures.

## 3. Evidence about AI tutors

- Human one-to-one tutoring has long been the benchmark for effective instruction (Bloom 1984). Earlier intelligent tutoring systems came close to human tutors in a review of controlled studies (VanLehn 2011), and a meta-analysis found substantial average gains from intelligent tutoring (Kulik & Fletcher 2016).
- Design decides whether a generative AI tutor helps or harms. In a randomised trial with nearly a thousand high-school mathematics students in Turkey, an unrestricted GPT-4 assistant raised scores during assisted practice but students who had used it did worse once access was removed; a version with teacher-designed safeguards raised practice scores further and largely avoided that harm (Bastani et al. 2025).
- A tutor built on pedagogical best practices (brief responses, students attempting first, solutions supplied to the tutor to avoid errors) produced larger learning gains in less time than an active-learning class in a randomised trial in a university physics course (Kestin et al. 2025).
- Treat published effects as evidence about a design in a setting. Ask whether the candidate shares the design features that produced the effect, and whether the setting (age, subject, language, access) is similar.

## 4. Gates: requirements an agent must meet before it is ranked

Gates are pass-or-fail conditions; an agent that fails one is not ranked, whatever its scores, until it passes.

- **Data protection.** A lawful basis for processing learners' data and for any transfer abroad, a data-processing agreement, data minimisation, retention limits, no use of learners' data to train the vendor's models without a basis (GDPR, with its special protection for children; Turkey's KVKK; in the United States FERPA and COPPA).
- **Child safety.** Age-appropriate content filtering, no manipulative design, a route to report harmful output, no unsupervised open-ended chat for young children unless designed for it.
- **Prohibited and high-risk uses.** Under the EU AI Act, emotion recognition in education is prohibited except for medical or safety reasons, and systems that decide access or admission, evaluate learning outcomes (including when the result steers the learning process), assess the appropriate level of education or monitor students during tests are high-risk, with obligations for providers and deployers.
- **Accessibility and language.** Usable by the learners who must use it, in their language, with assistive technologies.
- **Institutional rules.** Procurement law, the ministry's or university's rules on digital tools, and any ethics approval needed for research use.

## 5. Criteria for ranking

Weight these for the decision at hand and grade each candidate with stated scales:

1. **Learning evidence**: unassisted, retained learning in comparable settings; quality of the studies (randomised, independent, pre-registered).
2. **Pedagogical design**: does it make learners attempt first, scaffold rather than hand over answers, give feedback on errors, adapt difficulty, and align with the curriculum?
3. **Accuracy**: measured error rate on a test set of curriculum items in the learners' language, with errors classified by severity.
4. **Teacher agency**: dashboards, control over what the agent does, visibility of learners' interactions, override.
5. **Equity and accessibility**: performance across groups, languages and devices; cost to families.
6. **Integration and cost**: fit with existing platforms, total cost per learner per year, vendor lock-in and exit.
7. **Learner acceptance**: wanted, but with a low weight, since it is not learning.

Rank with weighted criteria or fuzzy TOPSIS and report how far the weights must move to change the winner.

## 6. Testing an agent before buying it

- Build a test set of curriculum items (for example 100–200, covering topics and difficulty) with model answers; run each agent and count errors, classifying them as harmless, misleading or harmful.
- Red-team for safety: requests for answers to graded work, off-topic and harmful requests, attempts to extract personal data, prompts in the learners' dialects.
- Check behaviour on student-like attempts: does it give the answer away, or ask for an attempt and give hints?
- Record versions and dates; agents change silently.

## 7. Running a pilot

Randomise at class or school level where possible, or use a comparison group; pre-register the primary outcome (an unassisted test), a delayed retention test, and counter-measures (teacher workload, error reports, equity gaps). Keep the agent's configuration fixed during the pilot. Obtain ethics approval and informed consent where research is involved, and give learners in the comparison group access afterwards if the agent proves useful.

## 8. Governance after adoption

An owner for the agent; a log of versions and configuration; periodic accuracy and safety checks; a channel for teachers and learners to report problems; review of learning outcomes each term; an exit plan with data deletion.

## 9. Graph pattern and checklist

The selection question is the `question`; the definition of educational value is a `definition` node; gates are `rule` nodes applied by subsumption steps; candidate agents are `hypothesis` nodes in one group or `claim` nodes; their design features and measured results are `fact` or `evidence` nodes; published studies support claims by `defeasible.analogy` steps whose strength reflects the similarity of design and setting; the ranking is a computation with weights in `formal`; vendor claims and enthusiasm are objections answered by the definition of value; the pilot is an `action`; unknown effects in the local setting are `gap` nodes.

Checklist: learners, subject, setting and decision; the definition of value; evidence for each candidate's design; gates (data protection, child safety, prohibited and high-risk uses, accessibility, institutional rules); criteria and weights; accuracy test set and red-team results; ranking and sensitivity; pilot design; governance and exit.

## References

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), e2422633122. · Bloom, B. S. (1984). The 2 sigma problem: The search for methods of group instruction as effective as one-to-one tutoring. *Educational Researcher, 13*(6), 4–16. · Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning: An RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports, 15*, 17458. · Kulik, J. A., & Fletcher, J. D. (2016). Effectiveness of intelligent tutoring systems: A meta-analytic review. *Review of Educational Research, 86*(1), 42–78. · Regulation (EU) 2024/1689 (Artificial Intelligence Act), Art. 5(1)(f) and Annex III, point 3. · VanLehn, K. (2011). The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems. *Educational Psychologist, 46*(4), 197–221.
