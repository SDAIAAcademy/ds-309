---
course: "Responsible Data Science: Privacy, Fairness and Documentation"
code: "DS-309"
version: "2027.3.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-309/index.html"
---

# Responsible Data Science: Privacy, Fairness and Documentation

علم البيانات المسؤول: الخصوصية والإنصاف والتوثيق

Data Science Track · 4 teaching days + capstone day · 26 hours · Level 300

Find the personal data, including the fund's own formats, measure and reduce re-identification risk, release counts that resist differencing, mask test data and filter outputs, audit a screening model with fairness metrics, keep the audit running after release, and document a release so that someone else can rerun it

Participants take the synthetic applicant data and eligibility-screening model of a fictional public housing support fund through the checks a release needs: they detect personal data in fields and free text, including the fund's own identifier formats, choose release controls by guarantee and cost, measure re-identification risk and de-identify the table, publish differentially private counts, attack a minimum-group rule by differencing and defend it, mask a test copy that keeps formats and joins, and measure an output filter. They audit the model with fairness metrics by group and intersection, choose a criterion by the harm of each error, weigh two mitigations, set the scheduled output reviews and user training that keep the audit running, and write the datasheet, the intended-use and per-group performance statement, evidence-based risk scores and a rerun of a fairness claim. Synthetic data and multi-release privacy budgets are DS-405; calibration and explanation are DS-305.

**Who it is for:** Practitioners. Data scientists and analysts who have completed the level 200 set or can show equivalent work: an analysis they framed, carried out and explained to a stakeholder.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A public housing support fund.** A fictional public housing support fund (the case organisation) screens applications for housing support with an eligibility screening model. A researcher asks for an extract, the fund wants to publish district counts and run a statistics service, developers want a test copy of the applicant table, and internal audit wants the model audited and monitored: participants take 60,000 synthetic applicant records, a linkable public register, 12,000 scored and reviewed applications and a year of deployment records through every check a release needs. All data is synthetic, generated with a fixed seed, and planted with the problems the labs find.

## The course

### Day 1: Find the personal data

Slides: https://sdaiaacademy.github.io/ds-309/slides/day1.md

- **Session 1: Finding personal data, including the fund's own formats**
  - Tell direct identifiers, quasi-identifiers and sensitive attributes apart in a real table
  - Write detection rules for the fund's own identifier formats in fields and free text
  - Measure a detector's recall and precision on a labelled sample before trusting it
  - [Lab 1.1: Tag the fields and detect the fund's formats (AI-off) (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_1_tag_each_applicant.ipynb)
- **Session 2: Release controls: guarantee and cost**
  - Match a release to the control whose guarantee fits its use
  - Measure what a control costs the analysis before choosing it
  - Name the agreements, settings and output checks a control needs around it, and the risk that remains
  - [Lab 1.2: Five releases, five controls (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_2_choose_release_controls.ipynb)
- **Session 3: Linkage attacks**
  - Explain how a linkage attack joins a release to an outside file
  - Run a linkage on quasi-identifiers and measure its success
  - Name what a successful link discloses
  - [Lab 1.3: Link the release to the register (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_3_re_identify_applicants.ipynb)
- **Session 4: Measuring disclosure risk**
  - Compute equivalence classes, uniqueness and k for a release
  - Compare candidate releases by record-level risk
  - Explain why k alone misses attribute disclosure
  - [Lab 1.4: Uniqueness and k for three releases (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_4_compute_unique_quasi.ipynb)

### Day 2: Release with less risk

Slides: https://sdaiaacademy.github.io/ds-309/slides/day2.md

- **Session 1: Generalisation and suppression**
  - Generalise quasi-identifiers along a hierarchy
  - Suppress the records that stay below k
  - Measure the utility cost on key statistics
  - [Lab 2.1: Reach k of five (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_1_reach_k_least.ipynb)
- **Session 2: Differential privacy for counts**
  - State what the differential privacy promise covers and what it does not
  - Add calibrated noise to counts with a library
  - Measure the error that a budget costs
  - [Lab 2.2: District counts at three budgets (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_2_release_district_counts.ipynb)
- **Session 3: Differencing attacks on minimum-group rules**
  - Recover one person's value from two answers that each pass a minimum-group rule
  - Audit a new query or release against every earlier one for differences below the threshold
  - Compare fixed tables, rounding and noise as defences by what each stops and what it costs
  - [Lab 2.3: Attack the minimum-group rule (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_3_differencing_attack.ipynb)
- **Session 4: Format-preserving masking and output filters**
  - Mask identifiers with a keyed, deterministic replacement that keeps format, check digit and joins
  - Verify a masked copy: validators pass, joins hold, no original value remains
  - Measure an output filter's recall and precision on seeded outputs, and choose to block or redact
  - [Lab 2.4: A masked test copy and an output filter (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_4_masking_and_filters.ipynb)

### Day 3: Audit for fairness

Slides: https://sdaiaacademy.github.io/ds-309/slides/day3.md

- **Session 1: Fairness metrics by group and intersection**
  - Compute selection rate, false negative rate, false positive rate and precision by group with intervals
  - Slice by an intersection of two attributes and mark the cells too small to read
  - Report each criterion's gap with its interval, without overclaiming
  - [Lab 3.1: Fairness metrics with intervals (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_1_compute_error_rates.ipynb)
- **Session 2: Criteria that conflict**
  - Show why the criteria cannot all hold when base rates differ
  - Force one criterion with group thresholds and measure what the others do
  - Choose a criterion from the harm of each kind of error
  - [Lab 3.2: Two criteria in conflict (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_2_show_two_fairness.ipynb)
- **Session 3: Oversight after release: scheduled output reviews and user training**
  - Set a schedule of output reviews by group, with a trigger that tells a real change from noise
  - Size an audit sample drawn by lot so that error rates by group can be read
  - Write what the users of a score are trained on: intended use, per-group limits and when not to rely on it
  - [Lab 3.3: A year of output reviews (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_3_output_reviews.ipynb)
- **Session 4: Mitigation and its cost**
  - Apply reweighting before training
  - Apply group thresholds after training
  - Compare accuracy and disparity, and recommend
  - [Lab 3.4: Reweighting and a threshold change (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_4_apply_reweighting_threshold.ipynb)

### Day 4: Document and assess

Slides: https://sdaiaacademy.github.io/ds-309/slides/day4.md

- **Session 1: Datasheets**
  - List what a datasheet of a de-identified release must answer
  - Fill each answer from a log, not from memory
  - Test a datasheet for completeness
  - [Lab 4.1: The datasheet of the release (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_1_write_datasheet_de.ipynb)
- **Session 2: Intended use and per-group performance**
  - Write the intended use as a decision, a population and a threshold, and the out-of-scope uses someone will try
  - Report performance by group and intersection with counts and intervals, against the outcome that matters
  - State the fairness criterion, the remaining gap and what the mitigation costs
  - [Lab 4.2: The screening model's intended use and per-group results (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_2_write_model_card.ipynb)
- **Session 3: Risk scores argued from evidence**
  - Argue a risk's likelihood and impact from a measured number: k, epsilon, a measured disparity
  - Choose a treatment and score the residual risk from a new measurement
  - Name a human reviewer for every high risk
  - [Lab 4.3: Score four risks (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_3_score_four_risks.ipynb)
- **Session 4: Evidence behind a fairness claim**
  - List the evidence a fairness claim must carry: metric, groups, threshold, rows, labels, interval and seed
  - Rerun a colleague's claim and find the undocumented choices that change it
  - Record gaps that the author can act on, and state the corrected claim
  - [Lab 4.4: Rerun a fairness claim (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_4_rerun_one_result.ipynb)

### Capstone: Capstone: the release pack

Slides: https://sdaiaacademy.github.io/ds-309/slides/capstone.md

## Capstone

A release pack for a second synthetic case (a scholarship allocation model): treated extract, public counts with a differencing check, fairness audit with a review schedule, datasheet, intended-use and per-group performance statement and evidence-based risk scores, in a public repository whose README reports measured risk, utility and disparities, defended in a ten-minute review

**What you submit:** A link to a public GitHub repository holding the release pack for the capstone's scholarship fund case: the treated extract with its release log, the public counts with their differencing check, the fairness audit with disaggregated metrics, intervals and a review schedule, the datasheet, the intended-use and per-group performance statement and the risk scores argued from evidence, with a README that reports the measured risk, utility and disparities and how to rerun them. The commit history is part of the evidence. Then a ten-minute review in which the assessor picks a slice and the participant recomputes one disparity live.

**Rubric:**

- Privacy: 25%
- Fairness audit: 25%
- Documentation: 20%
- Impact assessment: 20%
- Reproducibility: 10%

## Outcomes

- **LO1** Find the personal data in a table and its free text, including the fund's own identifier formats, and choose a release control by its guarantee and cost, given the applicant table and five described releases (Applied) Evidence: detection rules with measured recall and precision, and a decision table naming the control, its cost and the residual risk for each release
- **LO2** Measure re-identification risk from quasi-identifiers and reduce it while tracking analytic utility, given 60,000 synthetic applicant records and a linkable external file (Applied) Evidence: unique records, linkage success and three key statistics before and after treatment
- **LO3** Compute differentially private counts and test a release rule against differencing attacks, stating what each defence costs in accuracy, given three candidate budgets and the fund's minimum-group query service (Applied) Evidence: error-against-budget curves, a differencing attack with its audit, and a recommended setting
- **LO4** Prepare a masked test copy that keeps formats, check digits and joins, and measure an output filter's recall and precision before outputs leave the fund, given the applicant table and seeded draft outputs (Applied) Evidence: a masked copy that passes the validators and the join test, and a filter report with a block-or-redact rule
- **LO5** Audit a screening model with fairness metrics by group and intersection, choose the criterion that fits the decision, evaluate two mitigations and set the scheduled output reviews that keep the audit running, given a scored test set and a year of deployment records (Performance) Evidence: an audit report with disaggregated metrics, intervals, a recommendation and a review schedule with its triggers
- **LO6** Build the datasheet, the intended-use and per-group performance statement and the evidence-based risk scores a reviewer needs, and rerun a fairness claim to test its evidence, given the participant's capstone release (Performance) Evidence: a pack that a peer reruns and challenges, with each risk score argued from a measured number

## Tools

- **De-identification and disclosure risk:** ARX, sdcMicro
- **Differential privacy library:** OpenDP, diffprivlib
- **Personal data detection and masking:** Presidio, regular expressions with validation, keyed format-preserving replacement
- **Fairness metrics and mitigation:** Fairlearn, AIF360, Aequitas
- **Notebooks with pinned environments:** Jupyter or marimo with uv, R with Quarto and renv

## Prerequisites

- AE-201 Machine Learning Foundations and Model Evaluation
- DS-207 Responsible Data Practice in Analytical Work
- Trains and evaluates a classifier in Python
- Computes error rates and confidence intervals for proportions
- Setup: a laptop CPU with uv, or Google Colab. No lab calls or downloads a model. See labs/README.md.

## Sources

### National references

- [Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [Personal Data Destruction, Anonymization and Pseudonymisation Guideline, version 1.0 (SDAIA, August 2024)](https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf)
- [Data Classification Policy (National Data Management Office, SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [General Rules for Secondary Use of Data (SDAIA)](https://sdaia.gov.sa/Documents/GeneralRulesForSecondaryUseOfData_EN.pdf)
- [AI Ethics Principles, with Annexure A (AI ethics tools) and Annexure B (tools by lifecycle stage) (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)
- [National AI Risk Management Framework, full text in Arabic (SDAIA, April 2026)](https://sdaia.gov.sa/ar/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryAr.pdf)
- [National AI Risk Management Framework, English executive summary (SDAIA, April 2026)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf)

### Methods

- [Sweeney, Simple Demographics Often Identify People Uniquely (Carnegie Mellon University, 2000)](https://dataprivacylab.org/projects/identifiability/paper1.pdf)
- [Dwork and Roth, The Algorithmic Foundations of Differential Privacy](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf)
- [Denning, Denning and Schwartz, The tracker: a threat to statistical database security (ACM Transactions on Database Systems, 1979)](https://dl.acm.org/doi/10.1145/320064.320069)
- [Desai, Ritchie and Welpton, Five Safes: designing data access for research (UWE Bristol, 2016)](https://uwe-repository.worktribe.com/output/914745)
- [NIST SP 800-38G Rev. 1, Methods for Format-Preserving Encryption (draft)](https://csrc.nist.gov/pubs/sp/800/38/g/r1/2pd)
- [Brown, Cai and DasGupta, Interval Estimation for a Binomial Proportion (Statistical Science, 2001)](https://doi.org/10.1214/ss/1009213286)
- [Kleinberg, Mullainathan and Raghavan, Inherent Trade-Offs in the Fair Determination of Risk Scores](https://arxiv.org/abs/1609.05807)
- [Kamiran and Calders, Data preprocessing techniques for classification without discrimination (Knowledge and Information Systems, 2012)](https://link.springer.com/article/10.1007/s10115-011-0463-8)
- [Hardt, Price and Srebro, Equality of Opportunity in Supervised Learning](https://arxiv.org/abs/1610.02413)
- [Gebru and others, Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
- [Mitchell and others, Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)

### Tools

- [Presidio, personal data detection and anonymisation](https://presidio.dataprivacystack.org/)
- [OpenDP library documentation](https://docs.opendp.org/)
- [Fairlearn documentation](https://fairlearn.org/)
- [ARX data anonymization tool](https://arx.deidentifier.org/)
- [sdcMicro on CRAN](https://cran.r-project.org/package=sdcMicro)
- [AI Fairness 360](https://github.com/Trusted-AI/AIF360)
- [Aequitas](https://github.com/dssg/aequitas)
- [uv documentation](https://docs.astral.sh/uv/)

---

SDAIA Academy · Data Science Track · Responsible Data Science: Privacy, Fairness and Documentation

Course version 2027.3.0 · engine 1.0.4 · built 2026-12-15 · commit 74fdc0b
