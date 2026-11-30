# Measuring What Matters: An Explainable Skill for University Management Decisions

**Prof. Dr. Selçuk Topal**
Department of Mathematics (Matematik Bölümü), İzmir Demokrasi Üniversitesi, İzmir, Türkiye
ORCID [0000-0001-7074-2569](https://orcid.org/0000-0001-7074-2569) · [LinkedIn](https://www.linkedin.com/in/selcuktopal80)

Technical Report SRS-2026-18 · Version 1.0 · 30 November 2026 · Repository: <https://github.com/selcuktopalidu/semantic-reasoning-skills>

---

## Abstract

Universities are increasingly managed through indicators: publication counts, journal quartiles, citation scores, rankings, completion rates and student evaluations. Indicators are useful, but once they are tied to money or status they change the behaviour they were meant to measure. This report presents an open Agent Skill for university management decisions that makes that risk part of the argument rather than a footnote to it. The skill starts from a stated definition of the objective, separates the instrument from the aim, draws the mechanism by which an incentive works and the gaming paths it opens, pairs every target with a counter-metric, and plans evaluation with a comparison group. Contested evidence is kept contested: rival findings attack each other in the graph, and the checker reports whether the decision depends on how the dispute is resolved. In the worked case, a faculty considers paying a cash bonus for each article in a first-quartile journal. The graph rejects the scheme because it rewards a surrogate that the faculty's own definition of quality and international statements on research assessment reject, and it shows that this conclusion does not depend on the disputed evidence about whether such schemes lower quality.

**Keywords:** university management; research assessment; performance indicators; Goodhart's law; academic incentives; higher education policy; argumentation; explainable AI; large language models

---

## 1. Introduction

Most consequential decisions in a university are taken by committees with limited time: whether to reward publications, how to allocate posts between departments, how to use student evaluations in promotion, whether to chase a ranking. These decisions usually rest on an indicator, and the indicator usually stands for something harder to observe. Publication counts stand for research contribution, journal quartiles for the quality of an article, evaluation scores for teaching. The relation between indicator and aim is rarely stated, and so it is rarely examined.

The difficulty is old and well named. Goodhart (1984) observed that a statistical regularity tends to collapse once pressure is placed on it for control purposes, and Strathern (1997) gave the version that circulates in universities: when a measure becomes a target, it ceases to be a good measure. Campbell (1979) made the same point for social indicators, warning that quantitative measures used for decisions invite corruption and distort the processes they monitor. Muller (2018) documents the pattern across public services, universities included.

The skill described here treats this as a structural feature of university decisions. It asks for the objective in words before any indicator is used, draws the path from the instrument to the aim, and makes gaming an explicit part of the argument. It uses the graph format and checker of the collection (Topal, 2026a) and the management methods it shares with the skills for hospitals, banks, start-ups and strategy.

## 2. Indicators, incentives and the evidence about them

Research assessment is the clearest case. The San Francisco Declaration on Research Assessment asks institutions not to use journal-based metrics, such as journal impact factors, as a surrogate measure of the quality of individual articles or of researchers (DORA, 2013). The Leiden Manifesto sets out ten principles for research metrics, beginning with the principle that quantitative evaluation should support, not replace, qualitative expert assessment (Hicks et al., 2015). The Metric Tide report reached similar conclusions for the United Kingdom (Wilsdon et al., 2015), and the Agreement on Reforming Research Assessment commits its signatories to assessment based primarily on qualitative judgement supported by responsible use of indicators (CoARA, 2022).

The evidence on incentives tied to counts is more contested than these statements suggest. Butler (2003) found that after Australia began distributing research funds partly by publication counts, its share of internationally indexed publications rose by about a quarter while its relative citation impact fell. That finding became a standard example of perverse incentives. A later re-analysis by van den Besselaar, Heyman and Sandström (2017) disputed the decline in impact. What both sides accept is that counts responded to the incentive. Cash rewards per paper have also spread widely; Quan, Chen and Shu (2017) documented their growth and size at Chinese universities.

Teaching indicators raise parallel problems. Boring, Ottoboni and Stark (2016) analysed data from France and the United States and found that student evaluations of teaching were biased against female instructors, and more sensitive to that bias and to students' grade expectations than to how well the instructors taught. Using such scores for promotion therefore rewards something other than teaching quality and may disadvantage some staff systematically.

Quality assurance frameworks offer the alternative the skill follows. The European Standards and Guidelines ask institutions to define their own quality policy, involve stakeholders and use information for improvement (ESG, 2015); national agencies such as Turkey's Higher Education Quality Council apply them. Governance law, in Turkey the Higher Education Law No. 2547, decides which body may take a given decision, and academic freedom constrains what any body may decide.

## 3. The skill

The skill opens by fixing the frame: the body that decides and the bodies that must be consulted, the legal framework, the decision and its time horizon. It then asks for a definition of the objective in words, written as a definition node, because most disputes about university indicators turn out to be disputes about the aim. Options are claims. For each option the skill draws the mechanism by which it is supposed to work as a causal step, and beside it the gaming paths it opens. Statements of principle, such as DORA and the Leiden Manifesto, are rules. Published findings are evidence with a confidence, and where findings conflict they attack each other with a weight that reflects how far the dispute is settled.

Every target gets a counter-metric. A reward for publications is paired with field-normalised impact and expert review; a target for completion rates is paired with measures of what graduates can do; a ranking target is paired with the indicators the ranking ignores. Evaluation is planned before adoption: a pilot in some departments, with comparable departments as a control and a difference-in-differences analysis (Angrist & Pischke, 2009), is usually feasible even where randomisation is not.

## 4. A worked case

A faculty wants to raise the quality of its research, which it defines as field-normalised impact and expert judgement of what a piece of work contributes. The dean's office proposes a cash bonus for each article in a first-quartile journal, paid per article and per author. Figure 1 shows the graph the skill builds.

**Figure 1.** Reasoning graph for the proposed bonus, generated from `examples/graphs/university-management.json`.

<!-- BEGIN GENERATED: mermaid-university-management -->
```mermaid
flowchart TD
    Q1{"<b>Q1</b> Should the faculty pay a cash<br/>bonus per Q1 article to raise<br/>research quality?"}
    F1["<b>F1</b> Proposal (hypothetical): a cash<br/>bonus for each article in a<br/>first-quartile journal, paid per<br/>article and per author"]
    D1[\"<b>D1</b> Research quality, the faculty's<br/>stated aim, means field-normalised<br/>impact and expert judgement of<br/>contributions, not counts of …"\]
    R1[["<b>R1</b> DORA and the Leiden Manifesto: do<br/>not use journal-based metrics as a<br/>surrogate for the quality of<br/>articles or researchers …"]]
    I1(("Sub · v 1.00"))
    K1("<b>K1</b> The bonus rewards a surrogate of<br/>quality, not quality<br/><i>v 1.00</i>")
    R2[["<b>R2</b> When an indicator becomes a target<br/>it invites gaming and loses<br/>information (Goodhart, Campbell)"]]
    E1[/"<b>E1</b> After Australia tied funding to<br/>publication counts, its share of<br/>indexed publications rose by about<br/>a quarter (Butler 2003)<br/><i>p 0.90</i>"/]
    E2[/"<b>E2</b> Australia's relative citation<br/>impact fell over the same period<br/>(Butler 2003)<br/><i>p 0.80</i>"/]
    E3[/"<b>E3</b> A re-analysis disputes that impact<br/>fell (van den Besselaar, Heyman &<br/>Sandström 2017)<br/><i>p 0.80</i>"/]
    I2(("Mech · s 0.80 · v 0.80"))
    K2("<b>K2</b> The bonus would likely raise the<br/>number of Q1 articles<br/><i>v 0.80</i>")
    I3(("DMP · s 0.70 · v 0.50"))
    K3("<b>K3</b> Its effect on quality is uncertain<br/>and it invites gaming<br/><i>v 0.50</i>")
    I4(("DMP · s 0.90 · v 0.90"))
    I5(("DMP · s 0.90 · v 0.50"))
    C1(["<b>C1</b> Do not adopt the per-article<br/>bonus; fund research time, support<br/>staff and equipment, and assess<br/>research by expert review …<br/><i>v 0.80</i>"])
    X1[/"<b>X1</b> Incentives work: publication<br/>counts rise quickly under such<br/>schemes<br/><i>v 0.20</i>"\]
    G1("<b>G1</b> ? The faculty's own baseline: Q1<br/>output and field-normalised impact<br/>by department over five years")
    T1[\"<b>T1</b> If an incentive is wanted, pilot a<br/>quality-based scheme in volunteer<br/>departments with a comparison<br/>group and evaluate it by …"/]
    F1 --> I1
    D1 --> I1
    R1 --> I1
    I1 ==> K1
    F1 --> I2
    E1 --> I2
    I2 ==> K2
    F1 --> I3
    R2 --> I3
    E2 --> I3
    I3 ==> K3
    E3 -.->|attacks 0.50| E2
    K1 --> I4
    I4 ==> C1
    K3 --> I5
    I5 ==> C1
    K2 -->|supports| X1
    X1 -.->|attacks| C1
    D1 -.->|attacks 0.80| X1
    G1 -->|would sharpen| C1
    T1 -->|alternative| C1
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
    class F1 fact
    class D1 definition
    class R1,R2 rule
    class I1,I2,I3,I4,I5 inference
    class K1,K2,K3 claim
    class E1,E2,E3 evidence
    class C1 conclusion
    class X1 objection
    class G1 gap
    class T1 action
    linkStyle 11,17,18 stroke:#c0392b,stroke-width:2px,color:#c0392b
```
<!-- END GENERATED: mermaid-university-management -->

Two arguments reach the conclusion. The first is a subsumption. The bonus pays for the quartile of the journal in which an article appears, which is exactly the surrogate that the faculty's definition of quality and the DORA and Leiden statements reject. An instrument that rewards a rejected surrogate cannot be relied on to serve the aim, so the first argument concludes against the scheme with strength 0.9.

The second argument runs through the scheme's effects. Paying per article raises the return on each article, and the Australian evidence shows counts responding to such incentives, so the graph concludes with strength 0.8 that the number of first-quartile articles would rise. Whether quality would follow is uncertain. The rule that indicators used as targets invite gaming predicts specific responses: results divided into more papers, submissions steered towards journals just inside the first quartile, longer author lists. Butler's reported fall in impact supports the worry, but the re-analysis attacks it with weight 0.5. Under grounded semantics the attacked finding is not accepted, and the second argument drops out.

The conclusion keeps support 0.80 through the first argument alone. That is the useful result of the analysis: a committee member who believes Butler and one who believes the re-analysis can still agree that the scheme should not be adopted. The objection that "incentives work" is supported by the evidence on counts and is true as far as it goes. The definition of quality answers it, because more first-quartile articles is not what the faculty said it wanted. The graph closes with the faculty's own five-year baseline as a gap and a quality-based pilot, evaluated by difference-in-differences, as the alternative if an incentive is still wanted.

## 5. Discussion

The worked case shows two features that matter beyond it. The first is the role of the definition. Management discussions in universities often stall because participants use the same word for different things: for one, research quality means papers in good journals; for another, it means work that changes a field. Writing the definition into the graph forces the choice to be made once and makes every later step answerable to it. In this case the definition does most of the work, and it does so openly.

The second feature is the handling of contested evidence. Rather than choosing a side in the Butler debate, the graph records the dispute and lets the checker determine whether the decision depends on it. When it does not, the committee can move on. When it does, the dispute becomes the thing to investigate, and the gap node says what evidence would settle it for the faculty's own case.

The same pattern applies to other indicators. A proposal to weight student evaluations heavily in promotion would be tested against a definition of teaching quality, would meet the evidence of bias and weak relation to learning as an objection, and would be paired with peer observation and learning outcomes as counter-metrics. A proposal to chase a ranking would be tested against the institution's mission, with the ranking's own indicators shown as the instrument and the mission as the aim.

## 6. Limitations

The skill structures decisions; it does not decide them, and university governance rules determine who may. The worked case is hypothetical. Its strengths are judgements, chosen to reflect the state of the evidence as described in the sources, and other reasonable readers might choose differently; the graph makes the choices visible but cannot make them correct. The literature on incentives is large, and the skill's reference files summarise only part of it. The skill has not been evaluated empirically. Natural evaluations would compare decisions reached with and without the graph by committees facing the same proposal, and would follow schemes the skill recommends against, or for, to see whether the predicted effects appear.

## 7. Conclusion

University indicators are powerful because they are simple, and dangerous for the same reason. A skill that starts from the aim, separates it from the instrument, draws the gaming paths and keeps contested evidence contested lets a committee see whether its decision really depends on the things it is arguing about.

---

**Availability.** <https://github.com/selcuktopalidu/semantic-reasoning-skills>, folder `skills/university-management`; worked case in `examples/university-management.md`.

**Declaration of generative AI use.** The skill, the software and this report were drafted with the assistance of a large language model (Claude, Anthropic) at the direction of the author.

## References

Angrist, J. D., & Pischke, J.-S. (2009). *Mostly Harmless Econometrics*. Princeton University Press.

Boring, A., Ottoboni, K., & Stark, P. B. (2016). Student evaluations of teaching (mostly) do not measure teaching effectiveness. *ScienceOpen Research*.

Butler, L. (2003). Explaining Australia's increased share of ISI publications: The effects of a funding formula based on publication counts. *Research Policy, 32*(1), 143–155.

Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning, 2*(1), 67–90.

CoARA (2022). *Agreement on Reforming Research Assessment*. Coalition for Advancing Research Assessment.

DORA (2013). *San Francisco Declaration on Research Assessment*.

ENQA, ESU, EUA, EURASHE, et al. (2015). *Standards and Guidelines for Quality Assurance in the European Higher Education Area (ESG)*. Brussels.

Goodhart, C. A. E. (1984). Problems of monetary management: The U.K. experience. In *Monetary Theory and Practice: The U.K. Experience* (pp. 91–121). Macmillan.

Hicks, D., Wouters, P., Waltman, L., de Rijcke, S., & Rafols, I. (2015). Bibliometrics: The Leiden Manifesto for research metrics. *Nature, 520*(7548), 429–431.

Muller, J. Z. (2018). *The Tyranny of Metrics*. Princeton University Press.

Quan, W., Chen, B., & Shu, F. (2017). Publish or impoverish: An investigation of the monetary reward system of science in China (1999–2016). *Aslib Journal of Information Management, 69*(5), 486–502.

Strathern, M. (1997). "Improving ratings": Audit in the British university system. *European Review, 5*(3), 305–321.

Topal, S. (2026a). *Semantic Reasoning Graphs: Explicit, Checkable and Explainable Reasoning Skills for Language-Model Assistants* (Technical Report SRS-2026-01). İzmir Demokrasi University.

van den Besselaar, P., Heyman, U., & Sandström, U. (2017). Perverse effects of output-based research funding? Butler's Australian case revisited. *Journal of Informetrics, 11*(3), 905–918.

Wilsdon, J., et al. (2015). *The Metric Tide: Report of the Independent Review of the Role of Metrics in Research Assessment and Management*. Higher Education Funding Council for England.

## How to cite

```bibtex
@techreport{topal2026university,
  author      = {Topal, Sel{\c{c}}uk},
  title       = {Measuring What Matters: An Explainable Skill for University Management Decisions},
  institution = {Department of Mathematics, {\.I}zmir Demokrasi University},
  year        = {2026},
  type        = {Technical Report},
  number      = {SRS-2026-18},
  url         = {https://github.com/selcuktopalidu/semantic-reasoning-skills}
}
```
