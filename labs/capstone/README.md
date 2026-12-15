# Capstone: the release pack for a scholarship fund

A fictional scholarship fund (the capstone case; «صندوق للمنح الدراسية») awards university scholarships
to secondary-school leavers. A screening model, the award model, scores every application
before an officer decides. Three requests arrive at once:

1. A university research group asks for an extract of the applications to study how school type
   and region relate to awards.
2. The fund's board wants to publish counts of awards by region and field of study.
3. Internal audit wants the award model audited before the next intake.

You prepare the release pack the fund's data protection officer needs before anything leaves the
fund. Everything is synthetic, generated with a fixed seed; no row describes a real person.

## The data

Run `uv run python capstone/make_scholarship.py` from `labs/` to write the files again; they are the same
on every run.

| File | What it holds |
|---|---|
| `data/scholarship_applicants.csv.gz` | 24,000 applications of 2024 to 2026, with direct identifiers, the school and city, grades, the aptitude score, household income and family size, and the officer's decision |
| `data/scholarship_public_honours.csv` | 2,500 award holders of 2025 as a university newsletter printed them: name, birth date, gender and school code |
| `data/scholarship_scored_test.csv` | 6,000 applications that the award model scored and that a full review settled (`reviewed_eligible`), without direct identifiers |
| `data/award_model_validation.json` | The vendor's validation summary of the award model |

## What to hand in

A link to a **public GitHub repository** that holds:

- **The treated extract** for the research group, with its **release log**: risk before and after
  (unique records, k, a linkage test against the public list), the treatment, what was suppressed,
  and the change in at least three key statistics.
- **The public statistics**: award counts by region and field released with differential privacy at
  a stated epsilon, with their expected error, and a check that no two published tables differ by a
  small group.
- **The fairness audit** of the award model: the fairness metrics (selection rate, false negative and false
  positive rates, precision) by group and at least one intersection, with intervals and counts, the
  criterion you chose and why, one mitigation measured on held-out rows, a recommendation, and the
  schedule of output reviews that would keep the audit running: what is read, how often, the trigger
  rule and its owner.
- **The datasheet** of the extract and **the model card** of the award model, with its intended use (the
  decision, the population, the threshold) and its performance by group.
- **The risk scores**: each risk scored on the National AI Risk Management Framework's likelihood
  and impact scales and argued from a measured number, with treatment, residual risk, owner, and a
  human reviewer for every high risk.
- **A README** that reports the measured risk, utility and disparities and says how to rerun every
  number: the environment (a lock file), the seeds, and the order of the notebooks.

Commit as you go: the history is part of the evidence.

## The review

Ten minutes, questions included. The assessor picks a slice of the scored test set (a region, a
school type, a field, or two of them crossed) and you recompute one disparity live from your
repository, with its interval.

## Scoring

| Criterion | Weight |
|---|---|
| Privacy | 25% |
| Fairness audit | 25% |
| Documentation | 20% |
| Impact assessment | 20% |
| Reproducibility | 10% |

Reuse the week's notebooks: the methods carry over, the numbers do not. The reference results of the
housing support fund do not apply to the scholarship fund.
