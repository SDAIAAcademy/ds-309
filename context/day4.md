---
course: "Responsible Data Science: Privacy, Fairness and Documentation"
code: "DS-309"
version: "2027.5.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-309/slides/day4.html"
---

# Responsible Data Science: Privacy, Fairness and Documentation

## Day 4: Document and assess

Datasheets, intended use and per-group performance, risk scores from evidence, and a fairness claim rerun

#### [day4#title] Document and assess

*SDAIA Academy · Responsible Data Science: Privacy, Fairness and Documentation*

Day 4: Datasheets, intended use and per-group performance, risk scores from evidence, and a fairness claim rerun

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-309

#### [day4#agenda] Document and assess

*Today*

- **Session 1 · Datasheets**: What a datasheet of a de-identified release must answer, filled from the release log
- **Session 2 · Intended use and per-group performance**: The intended and out-of-scope uses, performance by group and intersection with counts and intervals, and the fairness criterion with its cost
- **Session 3 · Risk scores argued from evidence**: Each likelihood, impact, treatment and residual risk argued from a measured number, on the national framework's scales
- **Session 4 · Evidence behind a fairness claim**: A colleague's fairness claim rerun from their notebook and data: what evidence the claim needs, and the undocumented choices that changed it

#### [day4#review-day3] Gender alone shows no gap. Is the model fair?

*Review of Day 3*

**Question:** The modelling lead reports that eligible women and men are missed at 22.7% and 22.8%, and proposes to close the audit.

- A. Not shown: the intersection of gender and nationality must be checked too
- B. Yes: equal false negative rates by gender meet equal opportunity
- C. No: the selection rates by gender must also be equal
- D. Not until every region by gender by nationality cell is estimated

### Session 1: Datasheets

#### [day4#s1] Datasheets

*Session 1*

- List what a datasheet of a de-identified release must answer
- Fill each answer from a log, not from memory
- Test a datasheet for completeness

Course map: Day 4 of 4, session 1 of 4

#### [day4#why-document] A file without its documentation invites the wrong use

*The researcher opens the file: 59,707 rows*

What she cannot see in it:

- **293 records** were suppressed
- Income is **as recorded**, overstated for the self-employed
- The officer decision is **historical**, not a reviewed outcome

- **The datasheet answers.** A document that travels with the data: why it exists, what is in it, how it was made, and what it must not be used for.

#### [day4#datasheet-sections] Seven sections, two of them for de-identified data

*The sections*

- **Motivation.** Who asked, for what purpose, who approved.
- **Composition.** Records, fields released and removed.
- **Collection.** The source and what its fields really record.
- **De-identification.** Risk before, treatment, risk after, utility.
- **Residual risk.** The risk left after the treatment.
- **Uses · Maintenance.** Two sections: allowed and forbidden uses; contact and code.

#### [day4#from-the-log] Fill the datasheet from the release log, never from memory

*Where the numbers come from*

| Release log entry | Value |
| --- | --- |
| Unique on birth date, gender and postcode, before | 59,458 |
| Linkage success, before | 99.2% |
| Suppressed (rule: at most 1%) | 293 |
| k after treatment · links claimed | 5 · 0 |
| Largest change: mean income, Region R10 | -1.01% |

> The log records the run that was approved and released. A later rerun may give other numbers.

#### [day4#k-needs-context] The datasheet says "k = 5". What else must it say?

*One number is not a guarantee*

- The **quasi-identifiers**: birth band, gender, nationality, region
- The **suppression**: 293 records, and who they were
- What k does **not** cover: a class that shares one income or one disability value

- **Residual risks in the log.** Attribute disclosure in classes with one value; outside files holding other fields; suppression falling on non-Saudi applicants in small regions.

> **What goes wrong.** A datasheet that says "anonymised" and stops there. The extract is still personal data and stays Restricted.

#### [day4#cannot-rerun] Name what a reader still cannot rerun, and why

*The honest last section*

- **The treatment.** The source stays inside the fund. Acceptable: the code and seed 309 are named.
- **The linkage test.** Needs the register and the truth key, which the fund keeps for audit.
- **The study codes.** Only the data protection officer holds the mapping, by design.

#### [day4#check-datasheet] What must the residual risk section say?

*Checkpoint*

**Question:** The data scientist's draft says: "k = 5 was reached, so the extract is anonymous and no risk remains." The data protection officer sends it back.

- A. That k should be raised to 10 before release
- B. That the sharing agreement makes residual risk irrelevant
- C. That 99.2% of applicants can still be linked
- D. The risks k does not cover, and that the extract is still personal data

#### [day4#lab-4-1] The datasheet of the release

Lab 4.1 · 25 min

Write the datasheet for the de-identified release.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_1_write_datasheet_de.ipynb)

- [ ] Read the release log (4 min)
- [ ] Fill the composition and collection sections (7 min)
- [ ] Fill the de-identification and residual risk sections (7 min)
- [ ] Run the completeness check (5 min)
- [ ] Name what a reader still cannot rerun (2 min)
- [ ] ✱ Stretch: Add the distribution terms for the researcher: licence, retention and destruction

### Session 2: Intended use and per-group performance

#### [day4#s2] Intended use and per-group performance

*Session 2*

- Write the intended use as a decision, a population and a threshold, and the out-of-scope uses someone will try
- Report performance by group and intersection with counts and intervals, against the outcome that matters
- State the fairness criterion, the remaining gap and what the mitigation costs

Course map: Day 4 of 4, session 2 of 4

#### [day4#card-recall] An audit leans on three parts of a model's documentation

*The model's own document*

> **Recap.** A model card is a short document that says what a model is for, how it was tested and where it fails.

- **Intended use**: the decision, the population, the threshold
- **Per-group performance**: groups and intersections, with counts and intervals
- **Fairness**: the criterion, the gap, the cost

- **The screening model today.** No card, only a validation report.

#### [day4#intended-use] "Supports eligibility decisions." Which use does that rule out?

*A first draft of the card*

> **None.** Every later use fits that sentence, including the ones the audit warns against.

| A testable intended use states | The screening model |
| --- | --- |
| Decision supported | the order in which officers review applications; every decision must be an officer's |
| Population | applicants to this housing support programme, all regions, applications of 2023 to 2026 |
| Threshold | 0.5 marks "likely eligible"; a lower score must never decline without review |

#### [day4#which-accuracy] Which accuracy belongs in the card?

*One model, two figures*

- **88.1%** validation report: agreement with officers in Regions R12 and R08
- **84.8%** audit: against the reviewed outcome of 12,000 applications

> **84.8%.** Report accuracy against what really happened. The other figure measured agreement with biased labels, in two regions.

#### [day4#results-table] Per-group performance includes the intersection, with counts and intervals

*The card's results table*

| Group | Eligible | FNR | 95% interval |
| --- | --- | --- | --- |
| Women · Men | 2,413 · 3,928 | 22.7% · 22.8% | overlap |
| Women, non-Saudi | 295 | 29.8% | 24.9 to 35.3 |
| Men, non-Saudi | 216 | 26.9% | 21.4 to 33.1 |
| Region R11 | 282 | 31.6% | 26.4 to 37.2 |

#### [day4#per-group-limits] Turn the table into limits an officer can act on

*Per-group performance, for the user*

Eligible applicants scored below 0.5:

- **21%** income recorded (6,009 eligible)
- **61%** income missing (332 eligible)
- **65%** self-employed (774 eligible)

> The card says when not to rely on the score, in the terms an officer sees on the screen.

#### [day4#card-fairness] State the criterion, the gap, the mitigation, and what it costs

*The fairness section*

Prompt for Model card, Fairness:

```text
Held to equal opportunity: equal false negative rates, because the harmful error is declining an eligible applicant. Largest gap between gender and nationality groups: 12.9 points; group thresholds reduce it to 10.0 at the same accuracy, using gender and nationality, which needs approval. The lasting fix is verified income.
```

#### [day4#out-of-scope] Out-of-scope uses are the ones someone will try

*Limits*

- Declining an application **without an officer's review**, as happens to 37.4% in production
- Scoring applications for **another programme**
- Ranking applicants against each other for a **fixed budget**

- **Caveats.** Trained on officers' past decisions. Weaker when income is missing and for the self-employed; validated originally in two regions only.

#### [day4#check-card] A card that passes every section check

*Checkpoint*

**Question:** The modelling lead's card has all seven sections. Its results table shows gender and region, each with intervals. The internal auditor rejects it.

- A. The card omits the validation report's 88.1%
- B. It does not estimate every region by gender cell
- C. It hides the gap in gender by nationality
- D. The gap is not closed, so the card cannot be filed

#### [day4#lab-4-2] The screening model's intended use and per-group results

Lab 4.2 · 25 min

Write the intended-use and per-group performance sections of the screening model's card, with the fairness criterion and its cost.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_2_write_model_card.ipynb)

- [ ] Model details and intended use (5 min)
- [ ] The disaggregated results table (8 min)
- [ ] Fairness criterion, mitigation and cost (5 min)
- [ ] Limits and out-of-scope uses (4 min)
- [ ] Run the card check (3 min)
- [ ] ✱ Stretch: Write a one-paragraph summary of the card for applicants

### Session 3: Risk scores argued from evidence

#### [day4#s3] Risk scores argued from evidence

*Session 3*

- Argue a risk's likelihood and impact from a measured number: k, epsilon, a measured disparity
- Choose a treatment and score the residual risk from a new measurement
- Name a human reviewer for every high risk

Course map: Day 4 of 4, session 3 of 4

#### [day4#risk-recall] The national framework scores likelihood and impact from 1 to 4

*One scale for every risk*

| Score | Likelihood | Impact |
| --- | --- | --- |
| 1 · 2 | rare · unlikely | low · medium |
| 3 · 4 | likely · almost certain | high · catastrophic |

Level = likelihood × impact. Bands: 1 to 2 low · 3 to 6 medium · 8 to 12 high · 16 catastrophic.

A risk register lists each risk with its scores, treatment and owner.

#### [day4#pia-recall] The law asks for an assessment; this course measured the numbers it needs

*Where the scores go*

> **Recap.** A privacy impact assessment states, before processing starts, what it could do to people and how that is reduced.

> **This week's evidence.** k and links after treatment, epsilon and its error, an attacker's success, a measured disparity.

#### [day4#argue-from-evidence] Argue every score from a measured number

*A score needs a reason*

- **R4 · the statistics service.** Two allowed queries recovered 20 of 20 decisions. Likelihood 3. Impact 3: a decision on support disclosed. **Level 9, high.**
- **R2 · wrongful declines.** 30% of eligible non-Saudi women declined. Impact 3: support delayed or lost. Likelihood: your turn.

> **What goes wrong.** Scores by feeling, then adjusted until the table looks balanced.

#### [day4#check-likelihood] Which likelihood does R2 deserve?

*Checkpoint*

**Question:** R2's likelihood is scored 2, "unlikely", because officers can overturn the model. In production, the 37.4% of applications scored below 0.2 are declined with no officer review. In the audit, the model declined 1,444 of 6,341 eligible applicants.

- A. 2 is right, since officers review every decision
- B. 4: the harm is measured now, without an effective control
- C. 3, so that the level does not reach the catastrophic band
- D. 1, because the gender gap is only 0.1 points

#### [day4#treat-residual] What does a treatment change: the likelihood, or the impact?

*Treat and score again*

| Risk | Level | Treatment | Residual |
| --- | --- | --- | --- |
| R1 re-identification | 9 high | k of five, agreement, destruction | 3 |
| R2 wrongful declines | 12 high | officer review, verified income | 6 |
| R3 dashboard misread | 6 | expected error printed beside each count | 4 |
| R4 statistics service | 9 high | noise on every answer, repeats answered the same | 3 |

Usually the likelihood only: an applicant still harmed is harmed as much as before.

#### [day4#human-reviewer] Every risk has an owner; every high risk also has a human reviewer

*Who signs*

- **Owner**: runs the treatment and reports on it
- **Reviewer**: independent of the owner, signs the residual risk
- At the fund: R1, R2 and R4 go to **the internal auditor**

- **Accepting a high risk.** Not a data scientist's decision. The lab's register check rejects "accept" on a high band.

#### [day4#lab-4-3] Score four risks

Lab 4.3 · 25 min

Score four risks on the national framework's likelihood and impact matrix and propose treatments.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_3_score_four_risks.ipynb)

- [ ] Read the four risks and their evidence (4 min)
- [ ] Score likelihood and impact (7 min)
- [ ] Treat and score again (7 min)
- [ ] Name owners and reviewers (3 min)
- [ ] Run the register check (4 min)
- [ ] ✱ Stretch: Add a fifth risk from your own audit and score it

### Session 4: Evidence behind a fairness claim

#### [day4#s4] Evidence behind a fairness claim

*Session 4*

- List the evidence a fairness claim must carry: metric, groups, threshold, rows, labels, interval and seed
- Rerun a colleague's claim and find the undocumented choices that change it
- Record gaps that the author can act on, and state the corrected claim

Course map: Day 4 of 4, session 4 of 4

#### [day4#claim-evidence] A fairness claim is a number, and seven choices behind it

*What a fairness claim must carry*

| Evidence | Example for the screening model |
| --- | --- |
| Metric and groups | FNR, women against men |
| Threshold | 0.5, the deployed one |
| Rows and labels | all 12,000 reviewed applications; the reviewed outcome |
| Interval and seed | bootstrap: redraw the rows at random 200 times; seed 309 makes the draws repeatable |

> A claim that leaves one of these out can be rerun exactly and still be wrong.

#### [day4#peer-claim] "The screening model misses eligible men more often than eligible women"

*A peer's result*

**15.7% · 18.6%** claimed FNR, women · men; gap -2.9 points

- **The README says.** "I used the model's threshold and the scored test set. The interval is a bootstrap."

The code reproduces the claim exactly. Day 3 found 22.7% and 22.8%.

#### [day4#choices-move] Two choices differ from what the README lets you assume. Which one moves the gap?

*What the README does not make clear*

| Threshold | Missing income | Rows | Gap, women minus men |
| --- | --- | --- | --- |
| 0.45 (peer) | dropped (peer) | 11,367 | -2.9 pts |
| 0.5 | dropped | 11,367 | -3.7 pts |
| 0.45 | kept | 12,000 | +0.6 pts |
| 0.5 (deployed) | kept | 12,000 | -0.2 pts |

Keeping the dropped rows flips the sign.

#### [day4#useful-gap] "Results not reproducible." What can the author do with that?

*The reviewer writes back*

- **Where.** load(), the notna() filter.
- **Effect.** Gap -2.9 with the filter, +0.6 without it.
- **Fix.** Keep the rows, or state the filter and who it removes.

> A useful gap says where, by how much, and what to write.

#### [day4#corrected] On all rows at 0.5, no gender gap: the claim does not hold

*The corrected result*

Prompt for Review, corrected result:

```text
On all 12,000 reviewed applications at the model's threshold of 0.5, the false negative rate is 0.227 for women and 0.228 for men (gap -0.002, 95% bootstrap interval -0.020 to +0.018, seed 309).
```

#### [day4#check-review] Which gap explains the different number?

*Checkpoint*

**Question:** A peer reports an FNR gap of -2.9 points; your rerun on all rows at 0.5 gives -0.2. The bootstrap is unseeded, the threshold is 0.45, and 633 rows with missing income are dropped.

- A. The dropped rows: removing them alone takes the gap from +0.6 to -2.9
- B. The unseeded bootstrap, because each run differs
- C. The threshold of 0.45, because it differs from the documented 0.5
- D. A different pandas version on the peer's machine

#### [day4#lab-4-4] Rerun a fairness claim

Lab 4.4 · 25 min

Rerun a peer's fairness claim from their notebook and data, find the choices that move it and state the corrected claim.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_4_rerun_one_result.ipynb)

- [ ] Run the peer's code as given (5 min)
- [ ] Compare with the claimed number (4 min)
- [ ] Find the choices that move it (9 min)
- [ ] Record the gaps (5 min)
- [ ] State the corrected result (2 min)
- [ ] ✱ Stretch: Swap notebooks with a neighbour and rerun one of their Day 2 or Day 3 results

#### [day4#wrap-up] Write from the log, score from the evidence, rerun before you believe

*Day 4 · Three things to keep*

- **From the log.** Datasheet and card numbers trace to the approved run, with their limits stated.
- **From the evidence.** Likelihood and impact argued from measured numbers; a reviewer for every high risk.
- **Rerun the claim.** A filter nobody documented flipped a peer's fairness claim.

#### [day4#next] The release pack for a scholarship fund

*Next · Capstone*

- A treated extract with its release log
- A fairness audit with a review schedule, a datasheet, a model card and risk scores from evidence
- A public repository whose README says how to rerun every number
- Ten minutes: the assessor picks a slice and you recompute one disparity live
