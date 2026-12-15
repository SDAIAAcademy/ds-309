# Responsible Data Science: Privacy, Fairness and Documentation: labs

Sixteen notebooks, one per session, on the synthetic data of a public housing support fund (the case organisation), and a
capstone on a second synthetic case. Every lab runs on a laptop CPU or in Google Colab. No lab
calls a model API or downloads a model.

## Quick start

- **Google Colab:** open a notebook from the table below or from the course page; its first cell
  clones this repository and installs `requirements-colab.txt`.
- **Locally:** install [uv](https://docs.astral.sh/uv/), clone the repository, then from `labs/`:

  ```
  uv sync
  uv run jupyter lab
  ```

  `uv.lock` pins every library version used when the reference results were produced.

Run [`00_setup_check.ipynb`](00_setup_check.ipynb) ([Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/00_setup_check.ipynb)) once before Day 1: it imports every library,
reads one data file and prints what is missing.

| Unit | Session | Notebook |
|---|---|---|
| Day 1 | Session 1 · Finding personal data, including the fund's own formats | [`D1_1_tag_each_applicant.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_1_tag_each_applicant.ipynb) |
| Day 1 | Session 2 · Release controls: guarantee and cost | [`D1_2_choose_release_controls.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_2_choose_release_controls.ipynb) |
| Day 1 | Session 3 · Linkage attacks | [`D1_3_re_identify_applicants.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_3_re_identify_applicants.ipynb) |
| Day 1 | Session 4 · Measuring disclosure risk | [`D1_4_compute_unique_quasi.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_4_compute_unique_quasi.ipynb) |
| Day 2 | Session 1 · Generalisation and suppression | [`D2_1_reach_k_least.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_1_reach_k_least.ipynb) |
| Day 2 | Session 2 · Differential privacy for counts | [`D2_2_release_district_counts.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_2_release_district_counts.ipynb) |
| Day 2 | Session 3 · Differencing attacks on minimum-group rules | [`D2_3_differencing_attack.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_3_differencing_attack.ipynb) |
| Day 2 | Session 4 · Format-preserving masking and output filters | [`D2_4_masking_and_filters.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_4_masking_and_filters.ipynb) |
| Day 3 | Session 1 · Fairness metrics by group and intersection | [`D3_1_compute_error_rates.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_1_compute_error_rates.ipynb) |
| Day 3 | Session 2 · Criteria that conflict | [`D3_2_show_two_fairness.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_2_show_two_fairness.ipynb) |
| Day 3 | Session 3 · Oversight after release: scheduled output reviews and user training | [`D3_3_output_reviews.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_3_output_reviews.ipynb) |
| Day 3 | Session 4 · Mitigation and its cost | [`D3_4_apply_reweighting_threshold.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_4_apply_reweighting_threshold.ipynb) |
| Day 4 | Session 1 · Datasheets | [`D4_1_write_datasheet_de.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_1_write_datasheet_de.ipynb) |
| Day 4 | Session 2 · Intended use and per-group performance | [`D4_2_write_model_card.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_2_write_model_card.ipynb) |
| Day 4 | Session 3 · Risk scores argued from evidence | [`D4_3_score_four_risks.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_3_score_four_risks.ipynb) |
| Day 4 | Session 4 · Evidence behind a fairness claim | [`D4_4_rerun_one_result.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_4_rerun_one_result.ipynb) |

## How the labs work

- **Every lab starts from a supplied reference state** in `data/`, never from another lab's
  output. If you missed a session, the next lab still runs.
- **Exercises** are functions that raise `NotImplementedError` until you write them. The cell after
  each exercise has a safety net: if the exercise is not done, it loads the reference result from
  `data/reference/` and says so, so that the rest of the notebook still runs.
- **Checks** print ✅ when a result meets the lab's rule, and stop with "not yet" when it does not.
- **Outputs** go to `artifacts/<lab>/`, which you may keep for the capstone.
- **Quick mode:** set `DS309_QUICK=1` to run Labs 2.2 and 2.3 with fewer repetitions, for a first pass on a slow
  machine.
- The reference versions are in `solutions/`.

## The data

All data is synthetic, generated by `prepare_data.py` with the fixed seed 309; no row describes a
real person, and every national identifier and mobile number carries the marker `SYN`. To write the files again:

```
uv run python prepare_data.py
```

| File | Used in |
|---|---|
| `applicants.csv.gz`: 60,000 applications with identifiers, notes, income and decisions | Days 1 and 2 |
| `case_notes_labelled.csv`: 1,500 case notes labelled for the fund's own identifier formats | Lab 1.1 |
| `release_a_research_extract.csv.gz`, `public_register.csv` | Day 1, linkage |
| `payments.csv`, `draft_outputs.csv`: the payments table the test system joins, and 300 seeded draft outputs | Lab 2.4 |
| `screening_train.csv.gz`, `screening_scored_test.csv`, `screening_validation_report.json` | Days 3 and 4 |
| `screening_monthly_log.csv.gz`: a year of the screening model in service, 2,500 applications a month, with an audit sample | Lab 3.3 |
| `release_log.json`, `risks.json`, `peer/` | Day 4 |
| `screening_deployment_log.csv`, `income_audit.csv` | no lab since version 2027.3; still written so that the other files stay the same |

## Capstone

The brief and the data of the second case, a scholarship fund, are in
[`capstone/`](capstone/README.md).

## For maintainers

The notebooks are generated from the percent-format sources in `_src/` by `_tools/py2nb.py`
(`uv run python _tools/py2nb.py` from `labs/`), which also writes the solutions to `solutions/`.
Edit the sources, not the notebooks. The reference results in `data/reference/` are written by
running a source with `DS309_WRITE_REF=1`.
