# Changes

## 2027.6.0 (2026-12-20)

The course now promises only what it holds.

- Assessment: the supervised check is no longer promised, because the course holds no items for it. Its 20% is shared between the other two parts: the capstone release pack counts for 75% and the live recomputation for 25%. Passing stays at 70% overall and at least 60% on the capstone rubric. Changed in the README and on `rubric` (capstone day).
- AI policy: AI stays off in Lab 1.1. Changed in the README, on `how-this-course-works` (day 1) and in the lab's opening text.
- Pre-work: what the README asks for before Day 1 is the setup check and two topics to revise, so the format line now says "a short revision list before Day 1" in place of "guided pre-work".
- No slide id, checkpoint key, outcome, practice question, data file or lab code changed.

## 2027.5.0 (2026-12-20)

Corrections after every figure was checked against the labs. No answer key, lab computation or measured result changed.

- Fixed: the false negative rate of non-Saudi women is the largest gap between gender and nationality groups, not the largest gap of all, which is by region: `card-fairness` and `check-card` (day 4), and one line each in labs 3.4 and 4.2 and in `risks.json`.
- Fixed: the validation report's 88.1% can be recomputed (notes of `card-recall` and `which-accuracy`, day 4), and its file now says that it covers applications of 2023 to 2026, not only 2025 and 2026.
- Fixed: `fpe-how` (day 2) shows the national identifier of the applicant in the other two rows.
- Fixed: `attribute-disclosure` (day 1) says that the 661 uniform classes of release B all share "no"; the notes of `what-links-reveal` count the 2,879 named people with a recorded income; two notes say that most, not all, of release C's seven unique records are in small regions.
- Fixed: non-Saudi women are about 110 applications a month on `noise-in-small-groups` (day 3), and lab 3.3 gives about 80 men and 105 women; one of rule A's five false alarms came after the change (`two-trigger-rules`); the answer key now words rule A as the lab does.
- Fixed: the bootstrap on `claim-evidence` (day 4) draws 200 times, as lab 4.4 does; the explanation of `check-review` gives the share of eligible women that the model misses among the dropped rows.
- Fixed: the wording or figures of four practice questions, `q-privacy-06`, `q-privacy-29`, `q-fairness-20` and `q-documentation-24`. The keys are the same.

## 2027.4.0 (2026-12-20)

Paced for a room: each term is explained on the slide where it first appears, and points appear one press at a time in the order the notes speak them. Every slide id, answer key and measured number is kept.

- Added: day 1 slide `course-map`; `pdpl-recap` is now the opening recap "What this course assumes".
- Added: `terms` in `course.json`, the 60 terms the slides define, so that the check finds a term used before its definition.
- Changed: slides that ask the room for an answer have neutral headings and labels, and the answer appears on a press.
- Changed: `match-control` (day 1) matches two uses, not five; the other three are left to the checkpoint and to lab 1.2. `measured-cost` no longer lists the labs.
- Changed: `choose-by-harm` (day 3) teaches how to choose and leaves the fund's own choice to the checkpoint that follows; `check-mitigation` now comes before `recommendation`, and `check-likelihood` (day 4) right after `argue-from-evidence`.
- Changed: the opening text of labs 3.1, 4.2 and 4.3, one line each in labs 1.1 and 3.3, and the pre-work line in the README say what is needed in plain words instead of naming other courses. No lab code changed.
- Changed: the question of `check-likelihood` (day 4) now gives the fact it turns on, that 37.4% of applications are declined with no officer review; `user-training` (day 3) and `intended-use` (day 4) word the officer's decision as the rule, not the present practice. The key is the same.
- Changed: the session summaries of days 1, 3 and 4 say what each session does and name no other course; average risk and the keyed hash are explained where they first appear, and "protected attributes" is now "gender and nationality" on day 3 and in the explanation of one practice item.
- Fixed: `recommend-budget` (day 2) recommends the smallest of the three budgets tested; the two refreshes on `differencing` (day 2) are eight days apart.
- Fixed: `reweighting` (day 3) said that approved non-Saudi women gain weight; they lose it (0.92). Declined women and approved men gain weight, as lab 3.4 prints.
- Changed: `inputs-beside-outputs` (day 3) says how the income of the self-employed is mis-recorded, before session 4 relies on it; `linkage-after` (day 2) uses the same example as day 1.
- Fixed: one answer in lab 4.3 and several trainer notes now give the framework or the law as the reason for a rule.

## 2027.3.0 (2026-12-14)

Aligned with the Data Science badge track: synthetic data and privacy budgets across releases now belong to DS-405, bias types and the officer's review to DS-207, and classical model evaluation to AE-201. This course keeps what it uniquely owns and adds the topics the track gives it.

- Changed: prerequisites are now AE-201 Machine Learning Foundations and Model Evaluation (in place of DS-204) and DS-207 Responsible Data Practice in Analytical Work.
- Changed: day 1 session 1 is now "Finding personal data, including the fund's own formats": detection rules for the fund's applicant numbers and case references, with a check digit, measured for recall and precision on 1,500 labelled notes (`fund-formats`, `rule-shape-and-check`, `measure-a-detector`, `check-detector`); lab 1.1 measures four rules.
- Changed: day 1 session 2 is now "Release controls: guarantee and cost": five controls by what each guarantees, what defeats it and its measured cost, the cost of a minimum-group rule on small groups, and the Five Safes (`release-recall`, `measured-cost`, `cost-lands-on-small-groups`, `five-safes`); lab 1.2 is now `D1_2_choose_release_controls`.
- Replaced: day 2 session 3 "Budgets and composition" with "Differencing attacks on minimum-group rules" (pair attacks, the tracker, an overlap audit and noise as defences); lab 2.3 is now `D2_3_differencing_attack`.
- Replaced: day 2 session 4 "Synthetic data and leakage" with "Format-preserving masking and output filters" (a keyed format-preserving permutation, a reserved range, verification of a masked test copy, an output filter measured for recall and precision, block or redact); lab 2.4 is now `D2_4_masking_and_filters`.
- Changed: day 3 session 1 is now "Fairness metrics by group and intersection": selection rate, false negative and false positive rates and precision with Wilson intervals and counts, and gaps with Newcombe intervals; session 2 keeps the conflict and the choice by harm.
- Replaced: day 3 session 3 "Bias across the lifecycle" with "Oversight after release: scheduled output reviews and user training" (a review schedule, two trigger rules compared on a year of monthly data, inputs beside outputs, an audit sample per group, the officers' training note); lab 3.3 is now `D3_3_output_reviews` on the new `screening_monthly_log.csv.gz`.
- Changed: day 4 session 2 is now "Intended use and per-group performance", session 3 "Risk scores argued from evidence" (with one recall slide each for FN-106's scales and DS-207's impact assessment; R4 is now the statistics service), and session 4 "Evidence behind a fairness claim".
- Removed: slides on classification levels, secondary use, budget splits and ledgers, synthetic data, the national bias guide's types and the feedback loop, with their labs, reference results and `audit_findings.json`.
- Added: data files `case_notes_labelled.csv`, `draft_outputs.csv`, `payments.csv` and `screening_monthly_log.csv.gz`, each from its own random stream so that every earlier file is unchanged.
- Changed: `labs/_tools/differencing_and_feedback.py` is now `labs/_tools/differencing_numbers.py`, without the feedback-loop simulation.
- Changed: the practice bank is rewritten as 25 exam-style items, one or more per teaching session; items on removed sessions are gone.
- Changed: outcomes LO1, LO3, LO4, LO5 and LO6, the capstone brief and rubric notes, the sources (added Denning and colleagues on trackers, the Five Safes, NIST SP 800-38G Rev. 1 and Presidio; removed synthpop and SDV) and the answer key.
- Changed: the case organisation, its screening model and the capstone's fund and model are now described, not named ("a public housing support fund", "the screening model", "a scholarship fund", "the award model"); the 13 real region names in the data and on the slides are now coded labels Region R01 to R13 (in the old alphabetical order, so every number stays), and the district codes DA to DM. In the capstone data a city code is now its region code and a number (R12-C01), so Regions R01 and R02 no longer share city and school codes. The helper module, the data files and the capstone files that carried the old names are now `labs/fund.py`, `screening_*`, `scholarship_*`, `capstone/make_scholarship.py` and `award_model_validation.json`; the quick and reference switches are now `DS309_QUICK` and `DS309_WRITE_REF`.
- Added: day 3 session 1 slide `wilson`, the Wilson interval for one proportion (its five lines of code, against the estimate plus or minus two standard errors at 100 of 200, 3 of 4 and 0 of 8). AE-201 teaches bootstrap intervals for slices, not Wilson; `recap-intervals` and the day 2 `next` slide no longer say it does.
- Fixed: `pdpl-recap` (another purpose only in the cases PDPL Art. 10 lists, not a "compatible purpose"); the note on sensitive data in `three-kinds-of-field`; the expected look-alike count on `reserved-range` (about 360 of 60,000 in ten million values; the lab counts 324); women's selection rate on `at-one-threshold` (50.0%, as in Lab 3.1); the audit sample size on `audit-sample-by-group` (190 a month for ±5 points); the sections that follow Gebru and colleagues on `datasheet-sections`; the capstone's uniqueness in the answer key (96%, not 98%).
- Changed: the Arabic name of the screening model is «نموذج فرز الاستحقاق», on `the-case` and in the README.

## 2027.2.0 (2026-11-24)

- Added: disclosure by differencing two exact releases that overlap, and how to choose a defence (a differencing audit before an exact release, or noise with every release on one ledger), `differencing` and `differencing-defence` (day 2, session 3); stretch 2 of lab 2.3 subtracts two exact tables that overlap and charges both noisy tables to the ledger.
- Added: a feedback loop in which visits follow the score that was retrained on earlier visits, read from finds per file against finds per visit, and the sample drawn by lot kept beside it, `visits-follow-scores` and `audit-by-lot` (day 3, session 3); stretch 2 of lab 3.3 estimates the misses of the auto-declines from a sample drawn by lot.
- Added: two practice questions, `q-privacy-25` and `q-fairness-26`.
- Added: `labs/_tools/differencing_and_feedback.py`, which computes every number on the new slides.
- Tightened: `ledger` (day 2) and `evidence-f4-f5` (day 3) lose one line each to keep the sessions at their length.
