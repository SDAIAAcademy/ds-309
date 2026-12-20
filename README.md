<!-- academy:title -->
# Responsible Data Science: Privacy, Fairness and Documentation

علم البيانات المسؤول: الخصوصية والإنصاف والتوثيق

Data Science Track · SDAIA Academy · DS-309 · Level 300

Find the personal data, including the fund's own formats, measure and reduce re-identification risk, release counts that resist differencing, mask test data and filter outputs, audit a screening model with fairness metrics, keep the audit running after release, and document a release so that someone else can rerun it

Participants take the synthetic applicant data and eligibility-screening model of a fictional public housing support fund through the checks a release needs: they detect personal data in fields and free text, including the fund's own identifier formats, choose release controls by guarantee and cost, measure re-identification risk and de-identify the table, publish differentially private counts, attack a minimum-group rule by differencing and defend it, mask a test copy that keeps formats and joins, and measure an output filter. They audit the model with fairness metrics by group and intersection, choose a criterion by the harm of each error, weigh two mitigations, set the scheduled output reviews and user training that keep the audit running, and write the datasheet, the intended-use and per-group performance statement, evidence-based risk scores and a rerun of a fairness claim. Synthetic data and multi-release privacy budgets are DS-405; calibration and explanation are DS-305.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with a short revision list before Day 1 and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ds-309/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Find the personal data in a table and its free text, including the fund's own identifier formats, and choose a release control by its guarantee and cost, given the applicant table and five described releases | Applied | detection rules with measured recall and precision, and a decision table naming the control, its cost and the residual risk for each release |
| LO2 | Measure re-identification risk from quasi-identifiers and reduce it while tracking analytic utility, given 60,000 synthetic applicant records and a linkable external file | Applied | unique records, linkage success and three key statistics before and after treatment |
| LO3 | Compute differentially private counts and test a release rule against differencing attacks, stating what each defence costs in accuracy, given three candidate budgets and the fund's minimum-group query service | Applied | error-against-budget curves, a differencing attack with its audit, and a recommended setting |
| LO4 | Prepare a masked test copy that keeps formats, check digits and joins, and measure an output filter's recall and precision before outputs leave the fund, given the applicant table and seeded draft outputs | Applied | a masked copy that passes the validators and the join test, and a filter report with a block-or-redact rule |
| LO5 | Audit a screening model with fairness metrics by group and intersection, choose the criterion that fits the decision, evaluate two mitigations and set the scheduled output reviews that keep the audit running, given a scored test set and a year of deployment records | Performance | an audit report with disaggregated metrics, intervals, a recommendation and a review schedule with its triggers |
| LO6 | Build the datasheet, the intended-use and per-group performance statement and the evidence-based risk scores a reviewer needs, and rerun a fairness claim to test its evidence, given the participant's capstone release | Performance | a pack that a peer reruns and challenges, with each risk score argued from a measured number |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Find the personal data | Finding personal data, including the fund's own formats; Release controls: guarantee and cost; Linkage attacks; Measuring disclosure risk | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Release with less risk | Generalisation and suppression; Differential privacy for counts; Differencing attacks on minimum-group rules; Format-preserving masking and output filters | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Audit for fairness | Fairness metrics by group and intersection; Criteria that conflict; Oversight after release: scheduled output reviews and user training; Mitigation and its cost | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Document and assess | Datasheets; Intended use and per-group performance; Risk scores argued from evidence; Evidence behind a fairness claim | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone: the release pack |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

A fictional public housing support fund (the case organisation; «صندوق حكومي لدعم السكن») screens applications for housing support with an eligibility screening model («نموذج فرز الاستحقاق»). A university researcher asks for an extract, the fund wants to publish district counts and run a statistics service, developers want a test copy of the applicant table, and internal audit wants the model audited and monitored. All data is synthetic and generated with a fixed seed by `labs/prepare_data.py`: 60,000 applications with identifiers, free-text notes and decisions; 1,500 case notes labelled for the fund's own identifier formats; a public register that shares three fields with them; 12,000 applications that the screening model scored and a full review settled; and a year of the model in service.

Problems are planted in the data and each is found by a named lab: identifiers typed into case notes, the fund's own numbers in look-alike formats, quasi-identifiers that make almost every applicant unique, small groups that two allowed queries expose, seeded identifiers in draft outputs, income missing most often for non-Saudi women, a form change in mid-year that loses many of their income records, and a validation on the wrong labels. The trainer's key is `labs/solutions/answer_key.md`.

The roles (the case names no people): the director of eligibility and support, who owns the decisions; the data protection officer; the modelling lead, who built the screening model; a university researcher; the internal auditor, the human reviewer of high risks; and the data scientist, the role participants play.

## How the course is organised

- **One release, followed from request to review.** Day 1 finds the personal data, including the fund's own formats, chooses controls by guarantee and cost, and measures the risk; Day 2 treats it (k-anonymity, differential privacy, defences against differencing, masking and output filters) and measures what each costs; Day 3 audits the screening model by group and sets the reviews that keep the audit running; Day 4 writes the datasheet, the intended use and per-group performance and the risk scores, and reruns a peer's fairness claim.
- **Every lab starts from a supplied reference state**: the data files and, in `labs/data/reference/`, the results earlier labs would have produced. No lab depends on a participant's earlier run, and every exercise has a safety net.
- **Before Day 1.** Revise how to compute an error rate and a confidence interval for a proportion, and run `labs/00_setup_check.ipynb` once. The practice questions on the course page are a self-check, without marks.
- **Follow-up.** After the course: take one release or model at your workplace through the impact assessment and send the scored register, never the data.
- **AI policy.** AI off in Lab 1.1. In the other labs an assistant may explain methods and errors without producing the audit. In the capstone any use of AI is allowed and defended live.
- **Responsible use.** All data is synthetic. Privacy, release controls, fairness, oversight after release, transparency and accountability each have their own lab, and the risk register names a human reviewer for every risk scored high.
- **No model is called over an API and none is downloaded.** Every lab runs on a laptop CPU or in Google Colab.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Tag the fields and detect the fund's formats (AI-off) | [`D1_1_tag_each_applicant.ipynb`](labs/D1_1_tag_each_applicant.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_1_tag_each_applicant.ipynb) |
| 1.2 | Day 1 · Session 2 | Five releases, five controls | [`D1_2_choose_release_controls.ipynb`](labs/D1_2_choose_release_controls.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_2_choose_release_controls.ipynb) |
| 1.3 | Day 1 · Session 3 | Link the release to the register | [`D1_3_re_identify_applicants.ipynb`](labs/D1_3_re_identify_applicants.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_3_re_identify_applicants.ipynb) |
| 1.4 | Day 1 · Session 4 | Uniqueness and k for three releases | [`D1_4_compute_unique_quasi.ipynb`](labs/D1_4_compute_unique_quasi.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_4_compute_unique_quasi.ipynb) |
| 2.1 | Day 2 · Session 1 | Reach k of five | [`D2_1_reach_k_least.ipynb`](labs/D2_1_reach_k_least.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_1_reach_k_least.ipynb) |
| 2.2 | Day 2 · Session 2 | District counts at three budgets | [`D2_2_release_district_counts.ipynb`](labs/D2_2_release_district_counts.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_2_release_district_counts.ipynb) |
| 2.3 | Day 2 · Session 3 | Attack the minimum-group rule | [`D2_3_differencing_attack.ipynb`](labs/D2_3_differencing_attack.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_3_differencing_attack.ipynb) |
| 2.4 | Day 2 · Session 4 | A masked test copy and an output filter | [`D2_4_masking_and_filters.ipynb`](labs/D2_4_masking_and_filters.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_4_masking_and_filters.ipynb) |
| 3.1 | Day 3 · Session 1 | Fairness metrics with intervals | [`D3_1_compute_error_rates.ipynb`](labs/D3_1_compute_error_rates.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_1_compute_error_rates.ipynb) |
| 3.2 | Day 3 · Session 2 | Two criteria in conflict | [`D3_2_show_two_fairness.ipynb`](labs/D3_2_show_two_fairness.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_2_show_two_fairness.ipynb) |
| 3.3 | Day 3 · Session 3 | A year of output reviews | [`D3_3_output_reviews.ipynb`](labs/D3_3_output_reviews.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_3_output_reviews.ipynb) |
| 3.4 | Day 3 · Session 4 | Reweighting and a threshold change | [`D3_4_apply_reweighting_threshold.ipynb`](labs/D3_4_apply_reweighting_threshold.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_4_apply_reweighting_threshold.ipynb) |
| 4.1 | Day 4 · Session 1 | The datasheet of the release | [`D4_1_write_datasheet_de.ipynb`](labs/D4_1_write_datasheet_de.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_1_write_datasheet_de.ipynb) |
| 4.2 | Day 4 · Session 2 | The screening model's intended use and per-group results | [`D4_2_write_model_card.ipynb`](labs/D4_2_write_model_card.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_2_write_model_card.ipynb) |
| 4.3 | Day 4 · Session 3 | Score four risks | [`D4_3_score_four_risks.ipynb`](labs/D4_3_score_four_risks.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_3_score_four_risks.ipynb) |
| 4.4 | Day 4 · Session 4 | Rerun a fairness claim | [`D4_4_rerun_one_result.ipynb`](labs/D4_4_rerun_one_result.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_4_rerun_one_result.ipynb) |
<!-- /academy:labs -->

## Capstone

A release pack for a second synthetic case (a scholarship allocation model): treated extract, public counts with a differencing check, fairness audit with a review schedule, datasheet, intended-use and per-group performance statement and evidence-based risk scores, in a public repository whose README reports measured risk, utility and disparities, defended in a ten-minute review

**Submission:** A link to a public GitHub repository holding the release pack for the capstone's scholarship fund case: the treated extract with its release log, the public counts with their differencing check, the fairness audit with disaggregated metrics, intervals and a review schedule, the datasheet, the intended-use and per-group performance statement and the risk scores argued from evidence, with a README that reports the measured risk, utility and disparities and how to rerun them. The commit history is part of the evidence. Then a ten-minute review in which the assessor picks a slice and the participant recomputes one disparity live.

The case brief and its synthetic data are in [`labs/capstone/`](labs/capstone/README.md): a fictional scholarship fund («صندوق للمنح الدراسية») and its screening model, the award model, with 24,000 applications, a public list of award holders and 6,000 scored and reviewed applications. The review is ten minutes, questions included: the assessor picks a slice of the scored applications and the participant recomputes one disparity live from the repository.

| Criterion | Weight |
|---|---|
| Privacy | 25 |
| Fairness audit | 25 |
| Documentation | 20 |
| Impact assessment | 20 |
| Reproducibility | 10 |

## Assessment

| Part | Share of the mark |
|---|---|
| Capstone release pack, scored on the rubric above | 75% |
| Live review: recomputing a disparity on a slice the assessor selects | 25% |

The practice questions on the course page are a self-check on privacy controls, disclosure risk and fairness metrics. They carry no marks.

To pass: 70% overall and at least 60% on the capstone rubric. Authenticity rests on the release log and the commit history, and on the live rerun of one privacy or fairness result on a slice the assessor chooses. The certificate is a completion certificate with assessed work.

## Prerequisites

- AE-201 Machine Learning Foundations and Model Evaluation
- DS-207 Responsible Data Practice in Analytical Work
- Trains and evaluates a classifier in Python
- Computes error rates and confidence intervals for proportions
- Setup: a laptop CPU with uv, or Google Colab. No lab calls or downloads a model. See [`labs/README.md`](labs/README.md).

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **De-identification and disclosure risk:** ARX, sdcMicro
- **Differential privacy library:** OpenDP, diffprivlib
- **Personal data detection and masking:** Presidio, regular expressions with validation, keyed format-preserving replacement
- **Fairness metrics and mitigation:** Fairlearn, AIF360, Aequitas
- **Notebooks with pinned environments:** Jupyter or marimo with uv, R with Quarto and renv
<!-- /academy:tools -->

<!-- academy:sources -->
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
<!-- /academy:sources -->

### National references

- Personal Data Protection Law: https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf, and its implementing regulation: https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf
- Personal Data Destruction, Anonymization and Pseudonymisation Guideline: https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf
- NDMO Data Classification Policy: https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf
- General Rules for Secondary Use of Data: https://sdaia.gov.sa/Documents/GeneralRulesForSecondaryUseOfData_EN.pdf
- SDAIA AI Ethics Principles and their annexes of tools: https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf
- SDAIA AI Bias Reference Guide: https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf
- National AI Risk Management Framework: https://sdaia.gov.sa/ar/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryAr.pdf (full text, Arabic), with an English executive summary: https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf
