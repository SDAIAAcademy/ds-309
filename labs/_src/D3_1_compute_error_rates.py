# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=2.2", "fairlearn>=0.13"]
# ///
# %% [markdown]
# # Lab 3.1 · Fairness metrics with intervals
#
# Day 3 · Session 1 (Fairness metrics by group and intersection) · 25 min.
#
# Internal audit at a public housing support fund (the case organisation) asks whether its eligibility
# screening model treats some groups worse. You have 12,000 applications that the screening model
# scored and that a full review then settled. AE-201 read a model's errors by slice; here every
# slice gets the four metrics behind the fairness criteria (selection rate, false negative rate, false
# positive rate and precision), each with a 95% interval. You slice one intersection, mark the cells
# too small to read, and report each criterion's gap with its own interval.
#
# **Reference state.** `data/screening_scored_test.csv`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Confusion counts by group (5')
# - [ ] 2 · Four metrics with Wilson intervals (8')
# - [ ] 3 · One intersection (5')
# - [ ] 4 · Mark the cells too small to read (3')
# - [ ] 5 · One sentence per criterion's gap (4')
# - [ ] ✱ Stretch · Rebuild the table with Fairlearn's MetricFrame and compare

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-309.git"
    if not Path("/content/ds-309").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-309"], check=True)
    os.chdir("/content/ds-309/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("fund.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
import fund as U

test = U.load("screening_scored_test.csv")
THRESHOLD = 0.5
test["pred"] = (test["score"] >= THRESHOLD).astype(int)
test["y"] = test["reviewed_eligible"]
MIN_POS = 30
print(len(test), "reviewed applications ·", int(test["y"].sum()), "eligible ·", int(test["pred"].sum()), "passed by the model")

# %% [markdown]
# ## 1 · Confusion counts by group (5')
#
# For a support decision the two errors are not alike:
#
# | | eligible (review) | not eligible |
# |---|---|---|
# | **passed by the model** | true positive | false positive: support to someone not eligible |
# | **declined by the model** | **false negative: an eligible applicant denied** | true negative |
#
# ✏️ **Exercise** · Write `confusion(df, group)`: one row per value of `group` with `n`, `tp`, `fp`, `fn`, `tn`.

# %%
def confusion(df: pd.DataFrame, group: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    g = df.assign(tp=(df["pred"] == 1) & (df["y"] == 1), fp=(df["pred"] == 1) & (df["y"] == 0),
                  fn=(df["pred"] == 0) & (df["y"] == 1), tn=(df["pred"] == 0) & (df["y"] == 0))
    out = g.groupby(group)[["tp", "fp", "fn", "tn"]].sum().astype(int)
    out.insert(0, "n", out.sum(axis=1))
    return out
    # END SOLUTION

# %%
GROUPS = ["gender", "nationality", "region"]
try:
    conf = {g: confusion(test, g) for g in GROUPS}
except NotImplementedError:
    conf = U.reference("lab31_confusion")
U.keep("lab31_confusion", conf)
print(conf["gender"])
U.check(all(int(c["n"].sum()) == len(test) for c in conf.values()), "every breakdown adds up to 12,000")

# %% [markdown]
# ## 2 · Four metrics with Wilson intervals (8')
#
# | Metric | Formula | The criterion that equalises it |
# |---|---|---|
# | selection rate | (tp + fp) / n | demographic parity |
# | false negative rate (FNR) | fn / (tp + fn) | equal opportunity |
# | false positive rate (FPR) | fp / (fp + tn) | with the FNR: equalised odds |
# | precision | tp / (tp + fp) | predictive parity |
#
# Attach a 95% Wilson interval to each (`U.wilson`), and keep the count it was computed from.
#
# ✏️ **Exercise** · Write `rates(c)` from a confusion table.

# %%
def rates(c: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    out = pd.DataFrame(index=c.index)
    out["n"] = c["n"]
    out["selection"] = (c["tp"] + c["fp"]) / c["n"]
    out[["selection_lo", "selection_hi"]] = [U.wilson(int(k), int(n)) for k, n in zip(c["tp"] + c["fp"], c["n"])]
    out["eligible"] = c["tp"] + c["fn"]
    out["fnr"] = c["fn"] / out["eligible"]
    out[["fnr_lo", "fnr_hi"]] = [U.wilson(int(k), int(n)) for k, n in zip(c["fn"], out["eligible"])]
    neg = c["fp"] + c["tn"]
    out["fpr"] = c["fp"] / neg
    out[["fpr_lo", "fpr_hi"]] = [U.wilson(int(k), int(n)) for k, n in zip(c["fp"], neg)]
    passed = c["tp"] + c["fp"]
    out["precision"] = c["tp"] / passed
    out[["precision_lo", "precision_hi"]] = [U.wilson(int(k), int(n)) for k, n in zip(c["tp"], passed)]
    return out.round(3)
    # END SOLUTION

# %%
try:
    table = {g: rates(conf[g]) for g in GROUPS}
except NotImplementedError:
    table = U.reference("lab31_rates")
U.keep("lab31_rates", table)
for g in GROUPS:
    print(table[g], "\n")
U.check(table["gender"].loc["F", "fnr_lo"] < table["gender"].loc["M", "fnr"] < table["gender"].loc["F", "fnr_hi"],
        "women's and men's false negative rates are within each other's intervals")

# %% [markdown]
# **Look at** gender. The FNRs are equal; the selection rates and the FPRs are not. Which criterion
# holds depends on which metric you read: Session 2 explains why they cannot all hold.

# %% [markdown]
# ## 3 · One intersection (5')
#
# Gender alone looks even, and nationality shows a gap. Slice by both at once.

# %%
test["gender_x_nationality"] = test["gender"] + " | " + test["nationality"]
try:
    inter = rates(confusion(test, "gender_x_nationality"))
except NotImplementedError:
    inter = U.reference("lab31_intersection")
U.keep("lab31_intersection", inter)
print(inter)
U.check(inter["fnr"].idxmax() == "F | Non-Saudi", "non-Saudi women have the highest false negative rate")

# %% [markdown]
# ## 4 · Mark the cells too small to read (3')
#
# A rate from fewer than 30 eligible applicants is reported as "too few to estimate", with its
# count, never as a percentage. Slice region by gender by nationality and count the cells.

# %%
test["cell"] = test["region"] + " | " + test["gender"] + " | " + test["nationality"]
try:
    cells = rates(confusion(test, "cell"))
except NotImplementedError:
    cells = U.reference("lab31_cells")
small = cells[cells["eligible"] < MIN_POS]
print(len(cells), "cells ·", len(small), "with fewer than", MIN_POS, "eligible applicants")
print(small[["eligible", "fnr", "fnr_lo", "fnr_hi"]].head(8))
U.keep("lab31_cells", cells)

# %% [markdown]
# ## 5 · One sentence per criterion's gap (4')
#
# A gap between two groups needs its own interval, not two intervals side by side. `gap()` below uses
# Newcombe's method, which combines the two Wilson intervals.
#
# ✏️ **Exercise** · Write `sentence(name, g)`: one sentence with the gap, its interval and the counts.

# %%
def gap(c: pd.DataFrame, a: str, b: str, metric: str) -> dict:
    num = {"selection": lambda r: (r["tp"] + r["fp"], r["n"]), "fnr": lambda r: (r["fn"], r["tp"] + r["fn"]),
           "precision": lambda r: (r["tp"], r["tp"] + r["fp"])}[metric]
    (k1, n1), (k2, n2) = num(c.loc[a]), num(c.loc[b])
    p1, p2 = k1 / n1, k2 / n2
    (l1, u1), (l2, u2) = U.wilson(int(k1), int(n1)), U.wilson(int(k2), int(n2))
    d = p1 - p2
    return {"metric": metric, "a": a, "b": b, "gap": round(d, 3), "n_a": int(n1), "n_b": int(n2),
            "lo": round(d - ((p1 - l1) ** 2 + (u2 - p2) ** 2) ** 0.5, 3),
            "hi": round(d + ((u1 - p1) ** 2 + (p2 - l2) ** 2) ** 0.5, 3)}

test["nsw"] = np.where(test["gender_x_nationality"] == "F | Non-Saudi", "non-Saudi women", "everyone else")
nsw = test.assign(tp=(test["pred"] == 1) & (test["y"] == 1), fp=(test["pred"] == 1) & (test["y"] == 0),
                  fn=(test["pred"] == 0) & (test["y"] == 1), tn=(test["pred"] == 0) & (test["y"] == 0))
nsw = nsw.groupby("nsw")[["tp", "fp", "fn", "tn"]].sum().astype(int)
nsw.insert(0, "n", nsw.sum(axis=1))
GAPS = {"demographic parity": gap(conf["gender"], "F", "M", "selection"),
        "equal opportunity": gap(nsw, "non-Saudi women", "everyone else", "fnr"),
        "predictive parity": gap(conf["gender"], "F", "M", "precision")}

def sentence(name: str, g: dict) -> str:
    # BEGIN SOLUTION
    return (f"{name}: {g['metric']} of {g['a']} minus {g['b']} is {100 * g['gap']:+.1f} points "
            f"(95% interval {100 * g['lo']:+.1f} to {100 * g['hi']:+.1f}; from {g['n_a']:,} and {g['n_b']:,}).")
    # END SOLUTION

# %%
U.keep("lab31_gaps", GAPS)
try:
    lines = [sentence(k, g) for k, g in GAPS.items()]
except NotImplementedError:
    lines = U.reference("lab31_sentences")
U.keep("lab31_sentences", lines)
print(*lines, sep="\n")
U.check(GAPS["equal opportunity"]["lo"] > 0, "the gap in misses for non-Saudi women is above zero across its interval")
table_all = pd.concat({g: table[g] for g in GROUPS} | {"gender_x_nationality": inter})
table_all.to_csv(U.out("lab31") / "fairness_metrics.csv")

# %% [markdown]
# ## ✱ Stretch · Fairlearn's MetricFrame

# %%
from fairlearn.metrics import MetricFrame, false_negative_rate, false_positive_rate
mf = MetricFrame(metrics={"fnr": false_negative_rate, "fpr": false_positive_rate}, y_true=test["y"], y_pred=test["pred"],
                 sensitive_features=test[["gender", "nationality"]])
print(mf.by_group.round(3))
print("largest FNR difference between groups:", round(float(mf.difference()["fnr"]), 3))

# %% [markdown]
# ## Check yourself
#
# 1. Women and men have nearly equal FNR. Why can non-Saudi women still be declined more often?
# 2. A cell has 12 eligible applicants and an FNR of 50%. What do you write?
# 3. Why is the FNR the error to look at first for this decision?
#
# <details><summary>Answers</summary>
#
# 1. The marginal rates average over subgroups: a gap in a small intersection can vanish in both margins.
# 2. "Too few eligible applicants to estimate (12)", with the interval if you show anything at all.
# 3. A false negative denies support to an eligible applicant: the harm the fund exists to prevent.
# </details>
#
# **Carry forward.** `artifacts/lab31/fairness_metrics.csv` is the core of the audit report (LO5).
