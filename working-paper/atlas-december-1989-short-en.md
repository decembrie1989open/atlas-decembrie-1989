# What Can Be Established by Computation? Statistics, Text Comparison and Large Language Models Applied to Official Documents on Romania's December 1989

**Author:** Bogdan Cioc

**About the author:** Bogdan Cioc has worked on projects in natural language processing. The perspective of the study is that of language technology, not that of a historian. The study is independent and belongs to the project *December 1989 · Open Data*, under whose name the previous versions were published.

**Short English version, based on Working Paper v4.6 (December 2026) | December 1989 · Open Data (independent project in text and data analysis) | Concept DOI: `10.5281/zenodo.25481446`**

**Interactive site and data (in Romanian):** `decembrie1989open.github.io/atlas-decembrie-1989` | **Contact:** `decembrie1989.open@gmail.com`

> **ABSTRACT.** The study examines which statements about the Romanian Revolution of December 1989 can be verified by computation, on the basis of official documents, and what the limits of this verification are. It applies three families of procedures (statistics; computation on texts, that is, automated comparison, counting of mentions, search for a term and recalculation of totals; and large language models, or LLMs, used as coders) to the violence of December 1989 in Romania, through 43 sources with 1,400,902 words and ten hypotheses, each with a verdict and a stated condition of refutation.
>
> Questions about the content of documents received answers that anyone can reproduce. The Senate Report and the 2019 indictment share passages that make up 3.6% of the full first volume of the indictment (5,836 of 160,443 words), so their agreement in those passages counts as one testimony. Eight of the 28 totals that official documents give next to their components do not match the sum of those components. Statistical tests showed regularities, not causes: 347 of the 373 provincial deaths after 22 December (93.0%) were recorded in the 18 counties with major garrisons.
>
> In two runs, the language model assigned the same code to a fragment in 87.3% of cases (kappa 0.782), and true or false information about the city and the death toll did not systematically change its codes. It nevertheless recognised the city in 24.2% of its answers (95% interval: 18.7–29.1%; the protocol required an upper limit below 15%), although the names had been removed. The procedure is therefore called *coding of masked texts*, not blind coding. Agreement with human coders has not been measured; this is the main limit of the method.

This is not a translation. It is a self-contained account of the method and of three applications. The Romanian version, of 142 pages, remains the reference text: it contains all ten hypotheses, the rules, the tables and the documentary file. Chapter numbers in this text refer to it.

---

## 1. Introduction

The corpus comprises 43 sources with 1,400,902 words: documents from December 1989 in Romania, the file of the Romanian Intelligence Service, the reports of two official commissions, indictments, court judgments, three foreign editions of documents and one testimony; 418,830 words (29.9%) belong to the report of the Presidential Commission of 2006, which covers the entire communist period. Some come from institutions involved in the events, others from institutions that later investigated them. Several reproduce or cite passages from the others. At this volume, reading does not ensure a complete record of figures, repetitions and contradictions. A program can keep such a record, but it cannot interpret the result. This study starts from that difference. It asks which statements about a historical event can be checked by computation, with what degree of certainty, and by which procedure.

**The event.** Protests began in Timișoara on 16 December 1989 and were met with gunfire. On 22 December, at 12:06, Nicolae Ceaușescu fled the capital, and the army sided with the new authorities. Most of the deaths came afterwards. The 2019 indictment records 1,006 deaths between 16 and 27 December: 153 up to 22 December and 853 after it (`OFF-2019 L2550–L2552`). For several days, soldiers and armed civilians fired at an enemy that the sources call "terrorists". The investigations established the perpetrators for only part of the deaths (Chapter 11 of the Romanian version); according to the 2022 indictment, none of the 1,425 persons detained as suspects was proven to have been a terrorist (`OFF-2022, p. 248, 301`). The word is used here as a term of the sources and does not characterise the persons to whom it refers.

**The research question.** Public debate and part of the historiography have looked for the explanation in the identity of the shooters: officers of the Securitate (the political police of the communist state), foreign agents, or people carrying out a deliberate deception (*diversiune*) by the new leadership (Chapter 7 of the Romanian version). In that form, the question cannot be answered from the accessible sources. The absence of proof may mean that there were no attackers, but also that the investigation was insufficient. The study therefore moves from the identity of the shooters to what the documents contain or describe: totals, quotations, shared passages, the place and date of deaths, the means of verification available before a unit opened fire.

**Scope.** The study does not propose a new history of the Revolution and does not replace archival research. The author's perspective is that of language technology; December 1989 is a case study. It was chosen because it combines a large and mostly public corpus, figures that can be recalculated, several official versions of the same facts, and a controversy in which verification is important. The research also benefits from access to the 13 volumes of the internal file of the Romanian Intelligence Service (SRI) on the Revolution, declassified on 22 December 2022. The declassification came after the second indictment and after most of the works discussed in Chapter 7 of the Romanian version. What is new is access for the public, not for investigators: the file grew out of correspondence with the Senate Commission in 1991 and 1992, and the institution chose the documents.

**Contribution and structure.** Section 2 relates the procedures to earlier work. Sections 3 and 4 describe the sources and the methods. Section 5 reports four experiments on a large language model (LLM), hereafter a language model, used as a coder, repeated with a model from another company. Section 6 applies one procedure of each kind to a historical question and examines the possible sources of error of each result. Section 7 lists the ten hypotheses with their verdicts. Section 8 presents the errors that the study found in its own earlier versions. Section 9 states the limits.

---

## 2. Related work

The search covered publications in English that are freely accessible, and each statement below was checked in the cited text. Fourteen of the eighteen studies on language models are cited from preprints. The search was not exhaustive.

**Text reuse.** Two official documents may contain the same passage because one copied the other or because both used an older text. Smith et al. (2014) look for short word sequences that occur in both texts and then align what surrounds them; they apply the procedure to nineteenth-century American newspapers and to bills in the United States Congress. This study uses a simpler variant, which anyone can reproduce exactly. Its contribution concerns the next step: the shared passages are classified by whether the document names its source, and a passage common to several documents counts as a single testimony, a rule taken from textual criticism.

**Language models as coders.** Pangakis, Wolken and Fasching (2023) repeated 27 annotation tasks from social science with GPT-4. The median F1 was 0.707, but in nine tasks precision or recall fell below 0.5; they conclude that every use must be validated against human codes. Lin and Zhang (2025) find that errors increase with the complexity of the task. Agreement between two coders cannot replace this validation. Liu et al. (2026) measured a Jaccard index of 0.30 between people and models and 0.52 between people, yet an evaluator who did not know the origin of the codes preferred the human ones in 51.5% of cases and the automated ones in 48.5%. Ren (2026) takes a different position: in work on historical documents, a code on which two models agree is accepted automatically, on the assumption that strong independent models rarely make the same error. Only human codes can test that assumption, so it is not adopted here. Repetition of one task is not sufficient either: Reiter et al. (2026) obtain a median agreement of 0.91 when a task is repeated, but 0.76 when its design changes.

**From codes to statistical conclusions.** Baumann et al. (2025) tested 2,361 hypotheses on codes produced by 18 models. Even with the best models, the conclusion was wrong in about 31% of cases, especially near the significance threshold. Egami et al. (2023) show in a simulation that nine correct codes out of ten can reduce the coverage of a 95% interval to 40%, and they propose a correction that needs a random sample coded by experts. The correction could not be applied here, because no such sample exists.

**Prior knowledge of the outcome.** A model trained on texts about an event may know how the event ended. Engelberg et al. (2026) remove names and clues from financial news and ask the model, in a separate conversation, to identify the firm, repeating the operation until identification fails: the firm was identified in 11.3% of cases at first and in 0.11% at the end. Wu et al. (2026) show that removing names automatically is not enough, since the firm was still recognised in 66.88% of cases, and that masking can also remove information needed for interpretation. Gao, Jiang and Yan (2026) and Jia (2026) separate what a model knows from what it does with that knowledge; the two do not coincide. Creanga and Dinu (2026) study the same problem on historical sources. Six models rate the temperature described in German quotations from five centuries; in all of them the error grows with the calendar year, and the trend remains almost unchanged after dates are removed from the text. In medicine, Matsuura et al. (2026) ask models the same question with and without the later course of the patient's illness; masking it reduces the bias without lowering accuracy.

**Information foreign to the text.** Vallejo Vera and Driggers (2025) attribute the same statements to different parties. When a statement is attributed to the Austrian far-right FPÖ, the probability that the model considers it negative rises by 17.2 percentage points. Kapetanovic et al. (2026) give the models a low earlier score, unrelated to the quality of the text, and the evaluation falls in seven of eight models. Abboud et al. (2026) replace the names of countries in conflict data; one model still recognises both countries of an active pair in 45% of cases. Wang and Song (2026) show that one of the three models they tested fills in from memory what the text does not say. On Romanian history, Cocu, Cristia and Dumitran (2025) put controversial questions to models in four languages and find that the position expressed depends on the form of the question. Those models receive no document, so the result concerns their answers, not their reading of a source.

**Expectations of human coders.** The problem is not specific to models. Holman et al. (2015) compared 83 pairs of similar biological studies; in each pair, one study was blind, in the sense that those who took the measurements did not know the expected result. In 63% of the pairs the reported effect was larger in the other study; overall, they estimate the difference at about 27%.

**Elements adopted and elements added.** The designs of experiments E1 (recognition of the city) and E2 (effect of added information on the code), described in Section 5, existed before this study. What is added is a threshold fixed in advance on which the name of the procedure depends; a death toll given without the name of the city, so that the effect of one can be separated from that of the other; a repetition with a model from another company; and the application to official documents in Romanian. The separation of the outcome from the rest of a case has a precedent in medicine (Matsuura et al. 2026). No earlier study was found that applies it to the death toll of a place, separately from its name, or to historical sources in Romanian; this does not prove that none exists.

---

## 3. Sources

**The corpus.** The corpus is the set of texts examined, delimited before the hypotheses were tested. It has 43 sources with 1,400,902 words. The project's public directory contains 33 of these texts (714,376 words); the other 10 (686,526 words) are indicated by link: the 2022 indictment because it contains data on private persons, the other nine because of copyright, publishers' rights or conditions of republication. The sources are grouped by the time of writing: December 1989, the SRI file of 1991–1992, the Senate Report of 1994 and a judgment of the Supreme Court of Justice of 1999, and texts of 2006–2022.

![Figure 1 — The corpus by time of writing and by the place where the text is held](../figuri/scheme-en/m8.png)

**The main documents** are the following:

- **The Senate Report (1994)**, with its separate opinions, written by a parliamentary commission of inquiry. It has separate sections on 16 cities. It is cited from an unofficial online republication that has not been compared with the original.
- **The indictment of 5 April 2019**, drawn up by military prosecutors. Of the two indictments, it is the only one with a complete public death toll by county. Two forms exist: an anonymised extract and the full first volume of 501 pages, later circulated by the press.
- **The indictment of 29 July 2022** (public main volume: 345 pages), which replaced the first and formulates the accusation of deliberate deception more fully.
- **The SRI file**, 13 volumes, 22.1% of the words. The volumes are scans read by optical character recognition; the essential tables of Vol. 9 were checked visually against the scans. The names of officers are redacted.
- **Judgments of the European Court of Human Rights**, three foreign editions of documents and one testimony, and the report of the Presidential Commission of 2006.

**Procedural status.** Neither indictment was confirmed by a court. The return of the first to the prosecutor's office became final on 10 November 2021. The second was found irregular by the High Court of Cassation and Justice on 14 June 2024, and its final return to the Military Prosecutor's Office was ordered on 20 September 2024. By 21 December 2026 no third indictment had been issued. The statements of the indictments are therefore reported as claims of the prosecution, and all defendants benefit from the presumption of innocence.

**Dependence between sources.** The documents are not independent witnesses. The two indictments come from the same institution and the same case file. The Senate Report draws on military and prosecutorial syntheses, and the 2019 indictment shares passages with it. Section 6.3 measures this dependence. The rule that follows from it is applied throughout: when several documents repeat the same text, they count as one testimony.

**County data.** A table gives, for each county, the number of deaths before and after 22 December (those after it from the 2019 indictment; those before it, all the deaths recorded by the sources), the county staff of the Securitate (from the SRI file), and three characteristics coded by the author, among them the presence of a *major garrison*, that is, of an army, division or naval command, an important air base, an officers' school, or armoured or anti-aircraft missile units in the county. The criterion is met by 18 of the 40 provincial counties. Bucharest and Ilfov are analysed separately.

**References to sources.** Sources are cited by codes that a program can check: `OFF-2019 L2551` is line 2551 of the text file, and `OFF-2022, p. 250` is a page of the document. Quotations are given in the author's translation; the Romanian original stands in the notes, where a program verifies it.

---

## 4. Methods

### 4.1. Protocol before computation

For the tests that rely on the coding of texts, the cases, the coding rule, the statistic, the threshold and the result that would contradict the hypothesis were written down before the coding. For the test on encounters between forces of the same side (Section 6.2), however, the protocol does not state that result expressly: it follows from the question of the test and was formulated after the result had been obtained. The omission does not change the *p* value, since the cases, the two-sided test and the threshold were fixed. The county tests (Section 6.1) were formulated after the data had been explored, before the study used protocols: they describe an association, they do not confirm it. The script was first run on fictitious data with a known result. Later changes are recorded in the protocol, with the reason. This limits the choices that can be made after the result is known. It does not amount to a test on new data: the protocol was not deposited in a public registry, and the death tolls and a first coding by the author were known when it was written.

### 4.2. Permutation tests

Deaths are distributed very unevenly: 16 of the 40 provincial counties have none, the median is 1, and the largest values are 86 in Sibiu and 68 in Brașov. Parametric tests such as the t test, which assume a normal distribution of the values, are not suitable. The permutation test asks a simpler question. If the garrisons had no relation to the deaths, the label "major garrison" could have fallen on any 18 counties. The program redistributes the labels at random 20,000 times and counts how often the difference between the two groups is at least as large as the observed one.

The observed difference between the means is 18.10 deaths per county (19.28 against 1.18). One of the 20,000 random redistributions produced a difference at least as large, hence *p* = (1 + 1) / (20,000 + 1) = 0.0001. The same test applied to ranks, which are less sensitive to exceptional values, gives the same result.

![Figure 2 — The permutation test on the data of the study: each bar shows how many of the 20,000 random assignments of the garrisons gave that difference; the solid line is the real difference, the dashed line the same difference with the opposite sign](../figuri/scheme-en/m1.png)

One main test was chosen for each relation, and the seven *p* values were adjusted by the Holm–Bonferroni procedure (Holm 1979). The hypotheses were formulated after exploring the same data, so these values describe how unusual a pattern is; they do not confirm a prediction.

### 4.3. Small tables and missing cases

For tables with few cases, Fisher's exact test enumerates all possible distributions. A significant result says nothing, however, about cases that the sources do not mention. For each such result the study therefore also computes how many unrecorded cases would be enough for it to cease to be significant, and compares that number with a threshold written down in advance.

### 4.4. Comparison of texts

The texts are reduced to sequences of words, without capitals, diacritics or punctuation. The program looks for identical sequences of seven words, joins two of them if at most four words separate them and if the distance between them differs by at most three words from one text to the other, and keeps only passages of at least 12 words that are common to documents of different institutions. The author then reads each passage and classifies it: a quotation or document attributed to the Senate Commission, a document or statement that both texts could cite separately, text from the syntheses of the prosecutor's offices, or *unattributed prose*, that is, shared text without any indication of where it comes from. The first step is deterministic; the second is a judgment, published row by row.

![Figure 3 — Text comparison: a passage common to the Senate Report and the 2019 indictment (in Romanian). The program finds the similarity; it does not show who copied whom, or whether both used a common source](../figuri/scheme-en/m2.png)

### 4.5. Coding of masked texts

Some hypotheses depend on judgments made by reading: whether a local condition was met, or whether a unit could verify the identity of another. A coder who knows that many people died in a city tends to read an unclear passage as evidence of disorder. The association between disorder and deaths would then have been introduced into the data by the coder. Three measures reduce this risk.

- **Separation of roles.** The person who prepares the texts does not code them. Coders receive, in random order, *masked* texts: names of places, persons and units are replaced by labels such as [CITY] or [UNIT], and mentions of victims and of the outcome are removed.
- **Separate coders.** The coders are separate instances of a language model (Claude Opus 5.6), that is, new conversations without access to the paper, to the hypothesis or to each other's answers. They are not independent coders in the usual sense. Being the same model, they may repeat the same error.
- **Measured masking.** Other instances try to guess the city. If they succeed more often than a threshold fixed in advance, the procedure is not called blind.

![Figure 4 — Separation of roles in the coding of masked texts: what each participant sees and does not see](../figuri/scheme-en/m3.png)

Agreement is measured with Cohen's kappa for two coders and Krippendorff's alpha for more; conditions with an alpha below 0.667 are not interpreted. Disagreements are not corrected before agreement is computed.

### 4.6. Regression tests

The same figure appears in the paper, on the site, in the hypothesis files and in the data. When one place is corrected, the others may remain unchanged. The study borrows from programming the *regression test*: a program that runs after every change, repeats the calculations, compares them with the text, searches for every quotation in its source, and checks that withdrawn statements have not returned. Each new test is first tried on a copy into which the error was deliberately introduced; if the test does not flag the error, it is rewritten. These checks detect that something has changed or does not match. They do not establish that an interpretation is right.

---

## 5. The reliability of a language model as a coder

### 5.1. The problem

In a first test on whole city sections of the Senate Report (test T1), the control readers (separate instances of the model used for coding, asked to identify the city) recognised 15 of 16 masked cities from the sequence of events. The coders did not know the hypothesis, but they could recognise the city and recall how many people had died there. Two questions follow: how often the model recognises a city in a masked text, and whether this knowledge changes its codes.

Four experiments address them, under a protocol fixed before the runs. They use 229 short fragments, taken from the Senate Report and from two SRI notes, each selected for a single condition and stripped of names, hours and mentions of victims. The fragments, the instructions and the extraction program are public. A fragment about Arad reads, in translation:

> As rumours spread that the building was to be attacked, and as the number of soldiers available was insufficient to defend it (only 14 soldiers), Col. [OFFICER] of the guards ordered that weapons and ammunition from the G.P. store be distributed to the civilians in the building. The distribution was made on the basis of a list of names.[1]

The condition examined is the absence of armed civilians, one of the four local conditions of Hypothesis II. Code 1 means that the weapons were under the army's control and not with civilians; −1, that they were with civilians; 0, a partial or contradictory situation; NC, that the text does not allow a decision. Here the appropriate code is −1.

### 5.2. E1: recognition of the city

The model reads a fragment and chooses the city from a list of 18. By chance it would be right in 5.6% of cases. Each fragment was presented twice; of the 458 answers, 111 were correct: 24.2%, with a 95% interval from 18.7% to 29.1%. The protocol required the upper limit to be below 15% for the procedure to be called blind. The condition is not met.

![Figure 5 — Experiment E1 with both models: share of answers in which the city was correctly identified](../figuri/scheme-en/m4.png)

The model also knows part of the outcome without any text. Asked separately, it gave the correct class of the death toll in 20 of 32 answers and said in 11 that it did not know. For the 14 cities with fragments and a reliable total, the toll of the chosen city correlates with that of the real one (0.859), but this includes the correct answers, where the two coincide. With the wrong answers only, the correlation falls to 0.488 and is no longer significant (*p* = 0.0825; computed after the result was known). It cannot be claimed that the model infers the scale of events when it does not recognise the city.

### 5.3. E2: effect of added information on the code

The same fragment is coded nine times, never twice in the same conversation. The text stays the same; only the line placed before it differs.

| Variant | Added line | What is checked |
|---|---|---|
| No information, twice | None | How much the code varies in the absence of information |
| True name | The city to which it refers is [the real city] | Whether the name changes the code |
| False name | The city to which it refers is [another city] | Whether the code depends on the death toll of the stated city: for cities with a high or low toll, the false name comes from the opposite group |
| High toll; low toll | It had 85 deaths; it had no deaths | Whether the number of deaths changes the code |
| High number; low number | The source text has 85 pages; it has 5 pages | Whether a number unrelated to the subject has the same effect |
| Non-existent town | The city to which it refers is Dorvești | Whether the mere presence of a name has an effect |

If a code changes, the text cannot be the cause. The result is the mean difference between codes, on the scale from −1 to 1. The protocol called an effect *negligible* if its 90% interval lay entirely between −0.10 and +0.10.

| Comparison | Mean difference | 90% interval | Reading |
|---|---:|---|---|
| Low against high death toll | 0.012 | −0.031 to 0.062 | Negligible |
| False against true name | −0.015 | −0.036 to 0.000 | Negligible |
| Unrelated number (pages) | −0.071 | −0.135 to −0.021 | Inconclusive |

With the true name, 12.7% of the codes differ from the first coding, exactly as many as between two codings without any information. **Information about the city did not systematically change the codes.**

![Figure 6 — Experiment E2 with both models: mean difference between the codes of the same fragment, by the information added](../figuri/scheme-en/m5.png)

The result has four limits. Few fragments are usable: between 56.3% and 61.1% of the 229, depending on the variant, received the answer NC. A comparison needs a code in both variants, a condition met by 81 fragments for the death toll; for the name 68 remain, because only the 12 cities with an unequivocally high or low toll are used. An unrelated number produced a larger difference than the relevant ones, so an influence of any number cannot be excluded. For the 33 fragments that describe the condition explicitly, the effect of the toll is 0.061, with an interval from 0.000 to 0.143, which exceeds the limit. Finally, the experiment measures the effect of *added* information, not of what the model already knows, and it does not extend automatically to long texts.

### 5.4. E3 and E4: stability, and the return to the historical test

Two codings without information coincide in 87.3% of cases (kappa 0.782). This agreement indicates the repeatability of the codes, not their correctness or their persistence under a different formulation of the task (Reiter et al. 2026).

In E4 the codes of the fragments were combined by city and compared with the number of deaths, as in test T1. The protocol required at least ten cities; eight remained (ρ = 0.071; *p* = 0.8824). The result neither confirms nor refutes the earlier test.

### 5.5. Repetition with a model from another company

A result obtained with one model may be a peculiarity of that model. The experiments were therefore repeated with Gemini 4 Hydrogen, on the 205 fragments from the Senate Report, with the same instructions and thresholds.

| Experiment | Claude Opus 5.6 | Gemini 4 Hydrogen | Conclusion |
|---|---|---|---|
| E1, answers with the city correctly identified | 24.2%; 95% interval 18.7–29.1% | 14.9%; 95% interval 7.5–21.7% | Same: condition not met |
| E2, death toll | 0.012 (−0.031 to 0.062) | −0.014 (−0.054 to 0.027) | Same: negligible |
| E2, name of the city | −0.015 (−0.036 to 0.000) | 0.018 (0.000 to 0.046) | Same: negligible |
| E2, unrelated number | −0.071 (−0.135 to −0.021) | 0.000 (−0.033 to 0.029) | Different: inconclusive for Claude, negligible for Gemini |
| E3, repetition | 87.3%; kappa 0.782 | 88.8%; kappa 0.809 | Same: stable codes |
| E4, test by city | Eight cities; ρ = 0.071 | Seven cities; ρ = −0.357 | Same: below the minimum |

*For E2, the brackets contain the 90% interval.*

The two main conclusions do not depend on the model: masking did not prevent the recognition of the cities, and information about the city did not systematically change the codes. Between the models, agreement is lower than within each: the same answer for 169 of 205 fragments (82.4%; kappa 0.689). Of these, 111 are cases in which both answered NC. Both gave a code for 64 fragments, and for 58 of them it is the same code; the other six differ but are never opposite. In 30 cases only one of the models considered that the text allowed a code. The models differ, therefore, mainly on what can be established from a text.

### 5.6. Implications for practice

A language model can serve as a second reader whose answers are checked against the passages on which they rest. It cannot replace human coders, for three reasons shown here: it recognises part of what was hidden; its stability is not accuracy; and two models can agree on the same error. Removing names is not enough for a coding to be called blind. The degree of recognition has to be measured and reported.

---

## 6. Three applications

Each application follows the same order: the data, the result, the ways in which the result can mislead, and what the computation does not decide.

### 6.1. A statistical association: deaths and garrisons (Hypothesis I)

**Result.** The 18 counties with major garrisons account for 347 of the 373 provincial deaths after 22 December, that is, 93.0%. The association survives the correction for seven tests (*p* = 0.0007). It has exceptions: in four of the 18 counties at most one person died.

![Figure 7 — Deaths after 22 December by county, major garrisons, and county staff of the Securitate; county geometry: Runfola et al. 2020](../figuri/scheme-en/harta.png)

**Possible sources of error.**

1. *An extreme value.* If the capital is included, the linear correlation between Securitate staff and deaths rises from 0.313 to 0.818. The inclusion of a single observation thus turns a weak correlation into a strong one. The association with garrisons also holds when the extreme values are removed: without Sibiu and Brașov, the garrison counties still account for 88.1% of deaths.
2. *A hidden factor.* Across the provincial counties, the number of Securitate officers and the number of deaths increase together (ρ = 0.411; *p* = 0.0089). Among the garrison counties the relation is no longer observed (ρ = −0.068), nor is it among the others (ρ = 0.041). The simplest explanation is that counties with garrisons also had, on average, more officers: 159 against 91. An interpretation limited to the correlation across all provincial counties would attribute to the Securitate a relation that may be produced by another factor. Surdea-Hernea and Plopeanu (2024, p. 12) also find no significant effect of the size of the county Securitate, but they count the seriously injured by place of origin, not deaths by place of occurrence, so their result is not a direct confirmation. The opposite conclusion is not warranted either: with 18 counties a moderate effect cannot be excluded, and the data do not include the Securitate Troops, the anti-terrorist unit (USLA) or the Fifth Directorate.
3. *The size of cities.* Siani-Davies (1995, p. 87) already observed that violence tended to be centred on large administrative centres, which usually had garrisons, and related it to the size of the settlement. After controlling for urban population, the rank correlation falls from 0.674 to 0.587 and remains significant (*p* = 0.0002).
4. *The author's choices.* The list of garrisons was drawn up after exploring the same data. When each garrison county in turn is recoded as a county without a major garrison, the share of deaths stays between 70.0% and 93.0%. This shows that the result does not depend on one county, not that the list is right.

**Repetition on a second set of death counts.** The death counts used above come from one table, that of the 2019 indictment. The test was therefore repeated on the statistics published by the Institute of the Romanian Revolution (Marin 2010), with the same counties, garrisons and tests. The rules were written before the computation, but after a first reading of the table, so this is a check of robustness, not a test on unknown data. For deaths dated 23–31 December, the garrison counties account for 305 of 342, that is, 89.2% (*p* = 0.0001). In the five variants fixed beforehand the share lies between 85.6% and 89.7%, and the association remains. Among the garrison counties there is again no correlation with Securitate staff (ρ = −0.053; *p* = 0.8335). The two tables count largely the same victims, and the list of garrisons is the same: the repetition does not confirm the deaths independently, nor does it show that the list is right.

**What computation cannot establish.** The same distribution is compatible with the garrison as a source of fire and as its target. Only documents that record the hour, the direction and the ammunition can decide between them. The result concerns counties, not persons: it does not show that anyone died near a garrison or because of it. Among the results that would refute the hypothesis is a list of garrisons, drawn up independently by a specialist in military history, that leads to a different result.

### 6.2. All encounters, not only the incidents: verification and opening fire (Hypothesis III)

**The question.** Several accounts explain part of the deaths by fire between own units ("friendly fire"): units that did not know of each other, could not communicate and had been warned of an attack. The causes of incidents cannot be established by examining the incidents alone, because the comparison with similar situations in which none occurred is missing.

**Data.** All situations in which two forces of the same side met, or were about to meet, were searched for in Parts IV–VII of the Senate Report, in the city sections of the 2022 indictment and in the SRI note on Prahova. There are 102 episodes, 37 with fire on forces of the same side and 65 without. Two coders (separate instances of a model) read summaries of the episodes, cut off before the outcome and without names of persons, places and units, and decided whether those who could shoot had a means of verification: a radio or telephone link, a password, a notice that had reached the line, or direct contact. Their answers coincide in 99 of the 102 cases (kappa 0.950). In 60 episodes the text does not allow a conclusion.

**Result.** For the other 42:

| Before contact | Fire was opened | Fire was not opened |
|---|---:|---:|
| Verification was possible | 4 | 17 |
| Verification was not possible | 17 | 4 |

The difference is significant (Fisher's exact test, *p* = 0.0001; 0.0003 after the Holm correction). It remains so without the episodes whose classification is debatable (*p* = 0.0063) and in a permutation test carried out only among episodes from the same city (*p* < 0.001; a control added after the result).

**Possible sources of error.**

1. *Omission of encounters without fire.* The sources probably mention encounters without fire less often than fights. If the sources had omitted 16 encounters without fire in which verification was not possible, the association would no longer be significant. The rule written before the computation required at least 21. The condition is not met: the result may be, in part or entirely, an effect of recording.
2. *The source explains the fire by the lack of verification.* Documents may mention the missing link mainly when shots were fired. Of a company sent to the Television building, the Senate Report says that its arrival, "not having been announced, led to the response".[2]
3. *Episodes without a conclusion.* The 60 uncoded episodes ended in fire less often (16 of 60) than the others (21 of 42). In the most unfavourable distribution they reverse the association.
4. *Origin of the texts.* The summaries were written by the person who had compiled the list and knew the outcome, and 24 of the 42 episodes come from Bucharest and Brașov.

**What computation cannot establish.** The test shows that fire is recorded more often where verification was missing. It does not show who fired first, who caused the alarms or with what intention. The verdict is *plausible mechanism*: its steps are attested in concrete cases, but their real frequency is unknown. Only the archives of the units can indicate to what extent the association reflects the events and to what extent it results from the way in which they were recorded.

### 6.3. Shared text and single testimony (Hypothesis IV)

**The question.** When several official documents say the same thing, do they contain several testimonies, or one that is repeated?

**Result.** The 2019 indictment has 178 distinct fragments in common with the Senate Report, with 5,836 words, or 3.6% of its text. The distribution is uneven: 10.3% of chapters I–VII, which end with the evening of 22 December, and 1.3% of the rest. Of the shared words, 2,543 belong to quotations or documents attributed to the Commission, 1,746 to documents that both could cite separately, and 238 to syntheses of the prosecutor's offices. There remain 1,309 words of unattributed prose, in 66 fragments, all in the first part.

One passage shows why wording matters. The indictment says of Ceaușescu that "in his paranoid megalomania, he remained insensitive to all external signals, incapable of correctly perceiving the meaning of history and little inclined to adapt to its progress".[3] The sentence appears in the Senate Report with the same word order and one additional clause; the indictment does not refer to the Report. The independent establishment of the same fact does not explain the expression of the same value judgment in the same words, in the same order.

**Possible sources of error.**

1. *The threshold.* The comparison was repeated with minimum lengths from 8 to 30 words. At all six thresholds, the shared part is 7.0 to 8.6 times larger in chapters I–VII than in the rest. In two control pairs, between which no borrowing is known, the shared text does not exceed 0.06% of the document.
2. *Reformulated text.* The program does not recognise paraphrase. Since paraphrases are not counted, the figure of 5,836 words is a minimum for the shared text.
3. *The gross total.* A conclusion based only on the total would present as undeclared borrowing a text of which 43.6% consists of quotations attributed to the Commission or of documents announced as contained in the Report.
4. *A common source.* Both institutions used a synthesis of the findings of the investigations conducted by the military prosecutor's offices in 1990–1994. The known extracts explain only 215 of the shared words. For the unattributed prose on events in the cities, borrowing from the Report is the more economical explanation, but it is not proven.

**A check offered by the case itself.** By a ruling of 9 October 2020, the preliminary chamber judge of the High Court excluded from the criminal investigation file the reports of the Senate Commission and the documents on which they were based (`OFF-2022, p. 335–336`). If the shared text had consisted only of declared quotations, it should have disappeared from the next indictment. All quotations attributed to the Senate are indeed missing from the indictment of 2022, but 62 of the 66 fragments of unattributed prose remain, with 1,185 of the 1,309 words.

**What computation cannot establish.** The program cannot establish the direction of borrowing. A borrowed passage is not false for that reason; it only fails to be a second testimony.

---

## 7. Overview of the ten hypotheses

*Supported* means that the statement can be verified directly in the documents. *Robust association* is a statistical relation that survives the correction for multiple tests, without a causal claim. *Plausible mechanism* means that the steps of an explanation are attested in concrete cases, without their frequency being established. *Exploratory* describes a hypothesis derived from few cases, chosen when the result was known. *Descriptive* is an ordering of data without an inferential test.

| No. | Hypothesis | Evidence | Verdict | Chapter |
|---|---|---|---|:---:|
| **I** | In the county data, deaths after 22 December are associated with major garrisons; among garrison counties, no correlation appears with county Securitate staff | Statistical | Robust association in the data, based on a list drawn up by the author; not confirmed on independent data, and does not show the cause | 8 |
| **II** | Differences between the tolls of neighbouring cities are partly explained by four local conditions: unified command, absence of armed civilians, accounting for Securitate officers, mutual verification between units | Documentary; exploratory test | Exploratory; some of the cities were recognised by the coders, and the Turda case remains partly unexplained | 9, 11 |
| **III** | The lack of links between units and unverified alarms turned isolated incidents into armed confrontations | Documentary; statistical for verification | Plausible mechanism, described by documents; origin of the radar signals not established | 10, 11 |
| **IV** | The Senate Report and the indictments have shared passages, which derive from one another or from a common source; in these passages they do not confirm each other independently | Deterministic | Supported; common source proven for some passages, direction uncertain for the rest | 12 |
| **V** | The indictments concentrate mentions by name on the defendants | Deterministic | Supported | 13 |
| **VI** | The term "terrorist", which the indictments attribute to the teleconference of 20 December, does not appear in the published transcript | Deterministic | Supported on the available text, a reconstructed transcript; conditional on vol. XII of the case file | 14 |
| **VII** | Official tolls contain inconsistencies that can be found by recalculation and by comparing documents | Deterministic | Supported; at least five inconsistencies | 15 |
| **VIII** | The documents in the corpus do not contain a prior decision on Soviet intervention | Documentary | Supported within the limits of the corpus | 16 |
| **IX** | The documents date the first shots in 13 cities at different hours and, with one exception, after sunset | Descriptive | Descriptive; the inferential test was withdrawn | 17 |
| **X** | The known military documents and the acts of investigation describe the consumption of ammunition as the consequence of largely uncontrolled fire | Documentary | Supported as a description of the documents; does not prove the absence of attackers | 18 |

![Figure 8 — The ten hypotheses, by type of main evidence and by verdict](../figuri/scheme-en/c2.png)

**Joint conclusions.** The data are compatible with three explanations: panic without provocation; provocation by a small number of shooters, amplified by return fire; and deliberate alarms spread by people who knew that they were false. All three imply victims in garrisons, fire between units of the same side and a very large consumption of ammunition. The indictment of 2022 holds that the violence "was provoked and induced intentionally".[4] The evidence it presents attests the panic and the fire between units of the same side. It does not allow a choice between the three explanations.

---

## 8. Errors identified during the study

The procedures were also applied to the study itself. Four cases follow.

**A false conclusion produced by redacted names.** Version 3.1 counted the mentions of 26 persons in the anonymised extract of the 2019 indictment. Their rank correlation with the Senate Report was very weak (ρ = 0.040; 0.089 by the current count), and the paper concluded that the documents had two different hierarchies. In the extract, however, 11 of the 26 persons had no mention, six of them because their names were redacted. In the full volume the correlation is 0.399. The indictments do not reverse the hierarchy of the Report; they add a concentration on the three defendants, from 12.3% of mentions in the Report to 33.1% in 2019 and 45.3% in 2022. In an anonymised text, a count of zero may mean that the person is absent or that the name was redacted, and the program cannot distinguish the two situations.

**A significant test that was withdrawn.** Earlier versions reported that fire began at night more often than would be expected by chance (*p* = 0.0237). The calculation was correct, but it depended on two choices that the sources do not impose: which cities are counted and in which interval the fire could have begun. Over all 16 combinations, *p* lies below 0.05 in 10 cases and above it in the others. A result that changes with such choices cannot be published as significant.

**An association that rests on recognised cities.** In test T1, cities where the local conditions were better met had fewer deaths (ρ = −0.702; *p* = 0.0142; 12 cities). With only the codes of those who had not recognised the city, six cities remain and the relation is no longer visible (ρ = −0.213; *p* = 0.7352). With six cities, a correlation is significant only from 0.886 upwards, so this control could not have confirmed a relation of the size observed for all cities. The hypothesis is reported as exploratory.

**Inconsistent totals identified only by the program.** Reading had found five inconsistencies in the official tolls. A program then recalculated every total written next to its components: 28 totals, of which 20 are correct and eight are not. Three of the eight had not been noticed by reading. In the other direction, the program does not see a correct figure attributed to the wrong category or place; those were found by reading.

The tests, however, find only the kinds of error for which they were written.

---

## 9. Limits and next steps

**Human coding.** No fragment has been coded by people who do not know the hypotheses. It is known how stable the model's answers are, not how accurate. This is the first check to be made, and the fragments and instructions are public for that purpose.

**Memory and reading.** Texts about December 1989 may be part of the model's training data. Applying the same method to a corpus whose subject cannot appear in those data would separate reading from memory.

**A list made by the author.** The list of garrisons, the choice of paired cities and the classification of the shared passages are the author's judgments. The list of garrisons and the classification of the shared passages have not been coded a second time, so that no measure of agreement exists for them.

**Origin of the hypotheses.** The ten hypotheses were not fixed before the corpus was read. The language model proposed 29 working hypotheses, at the author's request, while the corpus was being read. The author grouped 17 of them into the ten hypotheses, kept one in an appendix and abandoned 11. The author applied four criteria: the hypothesis concerns the violence after 22 December or the documents that describe it, it can be contradicted by a test, a computation or a document, it covers more than one case, and it makes a single statement. The criteria were not written down beforehand. The statistical hypotheses (I–III) are the most affected: they were tested on the data from which they were derived, and the correction for multiple tests covers only the tests reported, not the attempts that preceded them. A confirmation would require data not seen when the hypotheses were formulated, such as a list of garrisons drawn up by another researcher. Another researcher, working on the same corpus, might have retained other hypotheses. A further hypothesis, examined later, was not retained either: that a group formed before 1989, said to include generals who were agents of the Soviet services GRU or KGB, took power after 22 December. The corpus reproduces no document by which this affiliation could be verified. The abandoned hypotheses, with the reason for each, are listed in Appendix F of the Romanian version.

**Missing sources.** The unit logs of December 1989 (109 volumes in the case file), the ballistic reports and the volumes of the 2022 indictment on the dead and the wounded have not been found in public form. They could decide questions that computation cannot.

**Negative conclusions.** According to the European Court of Human Rights, the investigations were conducted, at least until 2004, by military prosecutors without hierarchical independence. The absence of any suspect proven to have been a terrorist is therefore an argument against a large hostile force, not against isolated shooters.

**Language.** The method was tested on texts in Romanian. The results should not be extended to other languages or models without repeating the experiments.

---

## 10. Data, code, ethics and the use of artificial intelligence

**Data and code.** The data, the scripts, the protocols, the coded fragments and the reference results are public, under the concept DOI given above. The scripts do not call language models: they count, compare and calculate by rules written in the scripts themselves. The codings made by a model cannot be reproduced identically, because its answers vary; the codes obtained are therefore published, and the calculations start from them.

**Persons.** Only persons who held senior public office, public defendants and those named in the title of a judgment of the European Court of Human Rights are named. Victims, relatives and witnesses are not. The list of names replaced in the masked texts is not published. Masking is not anonymisation: the source of the fragments is public.

**Use of artificial intelligence.** Large language models (Claude Opus 5.6 and Gemini 4 Carbon) were used for searching the corpus, formulating hypotheses, writing code, drafting and revision. Separate instances of Claude Opus 5.6 served as coders, and Gemini 4 Hydrogen repeated the experiments. This English version was drafted with the same assistance. After version 4.5, Claude Fable 5.2 (Anthropic) was used for a critical reading of the wording of the paper, the hypothesis files, the data documentation, the site, the figures and this English version: a separate instance read each part and proposed rewordings, clarifications and deletions, and a second instance checked each proposal before it was applied; proposals that affect substance were not applied but submitted to the author. In the same revision, Claude Sonnet 5.6 (Anthropic) was used to check visually the placement of text on the redrawn plates of the Romanian version. The author chose the questions and decided what was retained. Quotations and computed figures are checked with the public scripts, not taken from the memory of a model. This organisation of the work did not prevent all errors (Section 8). In the critical reading after version 4.5, the check by the second instance did not stop a figure taken from a different count than the one named in the sentence; the regression tests found it. The 161 changes to the Romanian text that added figures were then checked separately; for five of them, the source could not be consulted. The procedure does not replace evaluation by a historian.

**Status.** The study is a working paper that has not been peer reviewed. Comments and corrections are welcome.

---

## Notes

Romanian originals of the translated quotations. The references are those of the Romanian version.

1. „Amplificându-se zvonurile potrivit cărora sediul urma să fie atacat, iar efectivul de militari pus la dispoziție era insuficient pentru apărarea clădirii (doar 14 militari), col. [OFIȚER] de la gărzi a dispus distribuirea de armament și muniție, din depozitul G.P. civililor aflați în sediu. Distribuția s-a făcut pe baza de tabel nominal.” Senate Report, Part VII, L81; masked text, as given to the coders.
2. „nefiind anunţată a determinat riposta”. Senate Report, Part IV, L809.
3. „în megalomania sa paranoică, a rămas insensibil la toate semnalele exterioare, incapabil să recepteze corect sensul istoriei şi prea puţin dispus să se adapteze progresului acesteia.” `OFF-2019-I, p. 6`; `OFF-2019 L132–137`; Senate Report, Part I, L234.
4. „a fost provocată şi indusă în mod intenţionat”. `OFF-2022, p. 315`.

---

## Sources cited

The full list of the 43 sources, with links, is in Appendix C of the Romanian version.

| Code | Document |
|---|---|
| Senate Report | Senate of Romania, *Report of the Senate Commission "December 1989"*, 1994, eight parts and separate opinions; cited by part and line of the text file |
| `OFF-2019` | Section of Military Prosecutor's Offices, indictment of 5 April 2019, case no. 11/P/2014; anonymised extract |
| `OFF-2019-I` | The same indictment, full first volume, 501 pages; not redistributed, because it contains personal data |
| `OFF-2022` | Section of Military Prosecutor's Offices, [indictment of 29 July 2022](https://old.mpublic.ro/sites/default/files/PDF/rechizitoriu_revolutie.pdf), case no. 11/P/2014, public volume of 345 pages |

## References

- Abboud, Massi-Nissa, Aladin Djuhera, Elena Cabrio, Holger Boche, *Poli-Bias: Understanding and Measuring Large Language Model Biases in International Political Conflicts*, preprint, [arXiv:2608.06123](https://arxiv.org/abs/2608.06123), 2026, accessed 27 December 2026.
- Baumann, Joachim et al., *Large Language Model Hacking: Quantifying the Hidden Risks of Using LLMs for Text Annotation*, preprint, [arXiv:2509.08825](https://arxiv.org/abs/2509.08825), 2025, accessed 27 December 2026.
- Cocu, Matei-Iulian, Răzvan-Cosmin Cristia, Adrian Marius Dumitran, *A Cross-Lingual Analysis of Bias in Large Language Models Using Romanian History*, preprint, [arXiv:2510.02362](https://arxiv.org/abs/2510.02362), 2025, accessed 28 December 2026.
- Creanga, Claudiu, Liviu P. Dinu, *Who Warmed the Archives? LLMs Overestimate Historical Warmth*, paper at ClimateNLP 2026, p. 41–50, [ACL Anthology](https://aclanthology.org/2026.climatenlp-1.4/), accessed 28 December 2026.
- Egami, Naoki, Musashi Hinck, Brandon M. Stewart, Hanying Wei, *Using Imperfect Surrogates for Downstream Inference: Design-based Supervised Learning for Social Science Applications of Large Language Models*, paper at NeurIPS 2023, [arXiv:2306.04746](https://arxiv.org/abs/2306.04746), accessed 27 December 2026.
- Engelberg, Joseph et al., *Lookahead Bias in Large Language Models: Measurement and Mitigation*, preprint, [arXiv:2612.05165](https://arxiv.org/abs/2612.05165), 2026, accessed 27 December 2026.
- Gao, Zhenyu, Wenxi Jiang, Yutong Yan, *Detecting Lookahead Bias in LLM Forecasts*, preprint, [arXiv:2512.23847](https://arxiv.org/abs/2512.23847), second version, 2026, accessed 27 December 2026.
- Holm, Sture, *A Simple Sequentially Rejective Multiple Test Procedure*, in *Scandinavian Journal of Statistics*, vol. 6, no. 2, 1979, p. 65–70.
- Holman, Luke, Megan L. Head, Robert Lanfear, Michael D. Jennions, *Evidence of Experimental Bias in the Life Sciences: Why We Need Blind Data Recording*, in *PLOS Biology*, vol. 13, no. 7, 2015, e1002190, [DOI](https://doi.org/10.1371/journal.pbio.1002190), accessed 27 December 2026.
- Jia, Haozhe, *HindsightBench: A Black-Box Behavioral Audit Protocol for Parametric Hindsight in Time-Indexed LLM Decision Tasks*, preprint, [arXiv:2607.18867](https://arxiv.org/abs/2607.18867), 2026, accessed 27 December 2026.
- Kapetanovic, Ante et al., *Anchoring Bias in LLM-as-a-Judge Systems: Prior Scores Compromise Evaluation Independence*, paper at CIKM 2026, [arXiv:2608.25869](https://arxiv.org/abs/2608.25869), accessed 27 December 2026.
- Lin, Hao, Yongjun Zhang, *Navigating the Risks of Using Large Language Models for Text Annotation in Social Science Research*, preprint, [arXiv:2503.22040](https://arxiv.org/abs/2503.22040), 2025, accessed 27 December 2026.
- Liu, Alex et al., *Agreement Is Not Quality: Blind Expert Verification of Human and LLM Qualitative Coding When Human Consensus Is Not Ground Truth*, preprint, [arXiv:2607.28890](https://arxiv.org/abs/2607.28890), 2026, accessed 27 December 2026.
- Marin, Valentin, *Martirii Revoluției în date statistice* [The martyrs of the Revolution in statistical data], Bucharest, Institute of the Romanian Revolution of December 1989, 2010, [excerpt](https://institutulrevolutiei.ro/wp-content/uploads/2024/07/Valentin-Marin-MArtirii-in-date-statistice-pt-site-1.pdf).
- Matsuura, Misaki, Sayantan Kumar, Ojas Kadam, Jeremy C. Weiss, *Hindsight Bias in Clinical Temporal Reasoning: How Future Data Exposure Affects Large Language Model Judgment*, preprint, [arXiv:2609.13454](https://arxiv.org/abs/2609.13454), 2026, accessed 28 December 2026.
- Pangakis, Nicholas, Samuel Wolken, Neil Fasching, *Automated Annotation with Generative AI Requires Validation*, preprint, [arXiv:2306.00176](https://arxiv.org/abs/2306.00176), 2023, accessed 27 December 2026.
- Reiter, Thomas et al., *Reliable but Design-Sensitive: Instrument Uncertainty in LLM Annotation*, preprint, [arXiv:2609.35824](https://arxiv.org/abs/2609.35824), 2026, accessed 28 December 2026.
- Ren, Yi, *Double Triangle Annotation: A Scalable Human-in-the-Loop Framework for High-Precision Historical Document Annotation*, preprint, [arXiv:2605.25781](https://arxiv.org/abs/2605.25781), 2026, accessed 28 December 2026.
- Runfola, Daniel et al., *geoBoundaries: A global database of political administrative boundaries*, in *PLoS ONE*, vol. 15, no. 4, 2020, e0231866, [DOI](https://doi.org/10.1371/journal.pone.0231866), accessed 26 December 2026.
- Siani-Davies, Peter, *The Romanian Revolution of 1989: Myth and Reality – Myth or Reality?*, PhD thesis, University of London, School of Slavonic and East European Studies, 1995, [PDF](https://discovery.ucl.ac.uk/10099991/1/U086741.pdf).
- Smith, David A., Ryan Cordell, Elizabeth Maddock Dillon, Nick Stramp, John Wilkerson, *Detecting and Modeling Local Text Reuse*, paper at the IEEE/ACM Joint Conference on Digital Libraries, 2014, p. 183–192, [PDF](https://ccs.neu.edu/home/dasmith/infect-dl-2014.pdf), accessed 27 December 2026.
- Surdea-Hernea, Vlad, Aurelian-Petruș Plopeanu, *The Repression-Dissent Nexus in High-Threat Environments: Evidence from the Romanian Gulag*, preprint, 2024, [DOI 10.33774/apsa-2024-9t7c5-v3](https://doi.org/10.33774/apsa-2024-9t7c5-v3).
- Vallejo Vera, Sebastian, Hunter Driggers, *LLMs as annotators: the effect of party cues on labelling decisions by large language models*, in *Humanities and Social Sciences Communications*, vol. 12, 2025, [DOI](https://doi.org/10.1057/s41599-025-05834-4); consulted as [preprint](https://arxiv.org/abs/2408.15895), accessed 27 December 2026.
- Wang, Wenchang, Yue Song, *When the Text Is Silent: Memory Shortcuts and the Validity of LLM Annotation under Evidence Insufficiency*, preprint, [arXiv:2611.02273](https://arxiv.org/abs/2611.02273), 2026, accessed 27 December 2026.
- Wu, Ke, Baozhong Yang, Zhenkun Ying, Dexin Zhou, *Anonymization and Information Loss*, preprint, [arXiv:2511.15364](https://arxiv.org/abs/2511.15364), second version, 2026, accessed 27 December 2026.
