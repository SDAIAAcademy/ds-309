# Answer key (trainers only)

The planted problems of the synthetic data, which lab finds each one, and the numbers each lab's
solution prints in full mode. A build for trainees leaves this folder out. All numbers come from
the reference runs with seed 309 and the versions pinned in `uv.lock`; quick mode (`DS309_QUICK=1`)
gives nearby values for Labs 2.2 and 2.3.

## Planted problems: the housing support fund

| Problem in the data | Where | Found in |
|---|---|---|
| Direct identifiers typed into free-text case notes (2,470 notes) | `applicants.csv.gz`, `case_note` | Lab 1.1 |
| The fund's own formats in case notes: applicant numbers with and without the hyphen, case references with a check digit (one in sixteen mistyped), and look-alike batch and voucher numbers | `case_notes_labelled.csv` | Lab 1.1 |
| Birth date, gender and postcode make almost every applicant unique, and 3,000 applicants appear in a public register | `release_a_research_extract.csv.gz`, `public_register.csv` | Labs 1.3, 1.4 |
| Suppression of small cells falls only on non-Saudi applicants at district by gender by nationality | `applicants.csv.gz` | Lab 1.2 |
| District counts with very small cells, and target applicants unique on district, gender and birth date | `applicants.csv.gz` | Labs 2.2, 2.3 |
| Draft outputs seeded with identifiers, some written without separators, and decoys of the same shape | `draft_outputs.csv` | Lab 2.4 |
| Self-employed income recorded at 1.5 to 2 times its verified value | `income_audit.csv` (600 rows) | Lab 4.2 (65% of eligible self-employed below the threshold); no lab reads the audit file since 2027.3 |
| Officers applied a family-home rule until July 2024 (7,773 rows decided under it) | `screening_train.csv.gz` | no lab since 2027.3 (DS-207 teaches bias types) |
| The Region R11 office declined eligible women at a higher rate (169 flipped decisions) | `screening_train.csv.gz`, `screening_scored_test.csv` | Lab 3.1 |
| Income missing more often for women, most often for non-Saudi women; the screening model learnt that missing income means decline | all `screening_*` files | Labs 3.1, 3.4, 4.2, 4.4 |
| From February 2026 a new upload form loses the income of 45% of non-Saudi women applicants | `screening_monthly_log.csv.gz` | Lab 3.3 |
| Validation on officers' decisions in two regions only (reported accuracy 0.881) | `screening_validation_report.json` | Lab 4.2 |
| Applications scored below 0.2 are declined without review and never get a label | `screening_deployment_log.csv` | Lab 4.2 (out-of-scope use) |
| A peer's result rests on an undocumented filter and threshold | `peer/` | Lab 4.4 |

## Expected results

**Day 1**

- 1.1: the tag table (AI-off); 2,470 notes carry a generic identifier. On the 1,500 labelled notes:
  applicant number, strict pattern recall 0.777 (65 missed), hyphen optional recall 1.0, precision
  1.0; case reference by shape recall 1.0, precision 0.715 (123 false positives); with the check
  digit recall 0.945 (17 mistyped missed), precision 0.951 (15 false positives). 125 notes hold a
  shape-only match (stretch).
- 1.2: R1 pseudonymisation, R2 de-identification, R3 aggregation, R4 differential privacy, R5
  format-preserving masking. Minimum group of 10 on approved counts: region by nationality loses 0
  of 26 cells; district by nationality 13 of 118 (72 people); district by gender by nationality 43
  of 235 (184 people, 0.68% of 27,189), all non-Saudi: 6.7% of non-Saudi women and 12.5% of
  non-Saudi men, 0% of Saudis.
- 1.3: 2,976 of 3,042 claimed links correct (precision 0.978, 99.2% of register applicants
  re-identified). On birth year instead of birth date: 1,595 claimed, 506 correct (precision
  0.317, success 0.169).
- 1.4: unique records 59,458 / 2,152 / 7 for releases A, B and C; average risk 0.996 / 0.129 / 0.004.

**Day 2**

- 2.1: five-year birth bands and region; 293 records suppressed; k = 5; largest change in a key
  statistic -1.01% (mean income, Region R10); 0 links after treatment.
- 2.2: mean absolute error 9.98 / 1.92 / 0.85 at epsilon 0.1 / 0.5 / 1; relative error in the ten
  smallest districts 16% / 3.1% / 1.5%; recommended 0.5.
- 2.3: the service answers DG-05 with 247 applicants, 109 approved. First target DH-06, a man
  born 1966-07-10, declined (1,344 and 612 with him, 1,343 and 612 without). Plain rule: 20 of 20
  decisions recovered. Overlap audit: 20 refused, 0 recovered; it refuses 12 of 177 honest queries.
  Noise at epsilon 0.5 per answer: the attacker is right 56.4% of 4,000 guesses. Stretch: the tracker
  recovers 20 of 20 through the audit.
- 2.4: 8,000 of 8,000 payments join the masked copy and case serials match; distinct values kept;
  no real applicant number left; 324 masked national identifiers equal another real one. Output
  filter: strict recall 0.92 (8 mobiles and 3 applicant numbers missed), precision 1.0; tolerant
  recall 1.0, precision 1.0, on 138 seeded drafts and 49 decoys. Exports and reports block, labels
  and replies redact. Stretch: 59,458 of 60,000 still unique on the masked copy.

**Day 3**

- 3.1: selection rate women 0.500, men 0.409; FNR women 0.227, men 0.228; FPR 0.096 and 0.056;
  precision 0.923 and 0.930; non-Saudi FNR 0.286; Region R11 0.316; non-Saudi women 0.298 (0.249 to
  0.353); 23 of 52 region by gender by nationality cells below 30 eligible. Gaps: selection women
  minus men +9.1 points (+7.2 to +11.0); FNR non-Saudi women minus the rest +7.4 (+2.4 to +13.0;
  295 and 6,046 eligible); precision women minus men -0.7 (-2.2 to +0.7).
- 3.2: forcing equal selection rates opens an FNR gap of 12.4 points between women and men.
- 3.3: rule A (one month more than 5 points below the baseline) fires 10 times, 5 false alarms, first
  true alarm 2026-02; rule B (two months pooled, upper bound below the baseline's lower bound) fires
  4 times, no false alarm, first 2026-03. Missing income for non-Saudi women 0.17 to 0.33 before,
  0.514 in 2026-02, 0.59 to 0.67 after. Audited FNR for non-Saudi women by quarter 0.220 (0.150 to
  0.311, n 100), 0.238, 0.353, 0.521 (0.422 to 0.618, n 96). Sample per group and month: 46 for
  plus or minus 10 points over a quarter, 190 for 5. Stretch: at 20 a month, Q4 0.31 to 0.62
  overlaps Q1 0.15 to 0.41.
- 3.4: on the reporting half, accuracy 0.845 throughout; FNR gap 12.9 points (baseline), 12.6
  (reweighting), 10.0 (group thresholds).

**Day 4**

- 4.1: seven sections, every De-identification number found in the release log.
- 4.2: accuracy 84.8% against the reviewed outcome; results by gender, nationality, gender by
  nationality and region; intended use as decision, population and threshold; caveats with the
  measured limits (61% below the threshold when income is missing against 21%, 65% of eligible
  self-employed); the card passes.
- 4.3: levels R1 9 (high), R2 12 (high), R3 6, R4 9 (high, the statistics service); residuals 3, 6,
  4, 3; reviewers on R1, R2 and R4.
- 4.4: the peer's code gives 0.157 / 0.186 / -0.029 as claimed. Variants: 0.45 dropped -0.029,
  0.45 kept +0.006, 0.5 dropped -0.037, 0.5 kept -0.002. The filter drops 633 rows, 65% of them
  women. Corrected: 0.227 against 0.228, gap -0.002, interval -0.020 to +0.018 (seed 309).

## Capstone: the scholarship fund

Generated by `capstone/make_scholarship.py`, seed 3090. Planted for participants to find:

| Problem | What a good pack shows |
|---|---|
| Birth date, gender and school code identify almost every applicant (96% unique), and 2,500 award holders are printed in a public list | a linkage test against `scholarship_public_honours.csv`, then generalisation (birth year or band, region or city instead of school) |
| Private-school grades run about 4 points higher for the same merit (measurement bias) | FNR by school type: about 4% for private against 16% for public schools |
| Aptitude scores are missing far more often in five remote regions, and the award model fills them with 0 | FNR about 24% in remote regions against 12% elsewhere; the cause in `award_model_validation.json`'s note |
| Officers in Region R04 declined some women applying for engineering (labelling bias in the training labels) | found only by slicing region by gender by field; the cells are small, so intervals matter |
| The vendor's accuracy (0.861) is measured against officers' decisions | accuracy against the reviewed outcome is about 0.837 |

Gender alone shows no gap (FNR about 13.9% for women and 13.1% for men): a pack that stops at gender
misses all of the above.
