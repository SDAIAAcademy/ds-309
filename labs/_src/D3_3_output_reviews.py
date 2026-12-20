# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=2.2", "numpy>=2.0"]
# ///
# %% [markdown]
# # Lab 3.3 · A year of output reviews
#
# Day 3 · Session 3 (Oversight after release: scheduled output reviews and user training) · 25 min.
#
# The audit of Sessions 1 and 2 was one day; the eligibility screening model decides every day. The
# fund agreed a schedule of output reviews: every month, selection rates by group; every quarter,
# error rates by group from an audit sample drawn by lot and reviewed in full. You run the first year
# of that schedule on the model's deployment records, find when each trigger rule fires and whether it
# was right to, read the audit sample, size it, and write what the officers who use the score are
# trained on.
#
# **Reference state.** `data/screening_monthly_log.csv.gz`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the deployment records and the review schedule (3')
# - [ ] 2 · Monthly selection rates by group with intervals (6')
# - [ ] 3 · Apply two trigger rules and find when each fires (6')
# - [ ] 4 · Error rates by group from the audit sample, by quarter (5')
# - [ ] 5 · Size the audit sample and write the training note (5')
# - [ ] ✱ Stretch · Find the smallest monthly audit sample that still detects the change within one quarter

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

# %% [markdown]
# ## 1 · Read the deployment records and the review schedule (3')
#
# | Review | How often | Read from | Owner | Goes to |
# |---|---|---|---|---|
# | Selection rate and missing-income share by group | monthly | every scored application | the fund's data scientist | the modelling lead |
# | False negative rate by group | quarterly | the audit sample: 50 applications per group per month, drawn by lot and reviewed in full | the internal auditor | the director of eligibility and support |
# | Trigger fired | within two weeks | the review above | the modelling lead | the director, who decides on the model's use |
#
# Each month 2,500 applications are scored. `reviewed_eligible` is filled only for the audit sample.

# %%
log = U.load("screening_monthly_log.csv.gz")
MONTHS = sorted(log["month"].unique())
GROUPS = sorted(log["group"].unique())
BASE = MONTHS[:6]  # the first six months in service set the baseline
print(len(log), "applications;", log.groupby("group").size().to_dict())
print("audit sample:", int(log["audit_sample"].sum()), "applications reviewed in full")

# %% [markdown]
# ## 2 · Monthly selection rates by group with intervals (6')
#
# ✏️ **Exercise** · Write `monthly(log, column)`: per month and group, the count, the rate of `column`
# (`passed` or `income_missing`) and its 95% Wilson interval.

# %%
def monthly(log: pd.DataFrame, column: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    g = log.groupby(["month", "group"])[column].agg(["size", "sum"]).rename(columns={"size": "n", "sum": "k"})
    g["rate"] = g["k"] / g["n"]
    g[["lo", "hi"]] = [U.wilson(int(k), int(n)) for k, n in zip(g["k"], g["n"])]
    return g.round(3)
    # END SOLUTION

# %%
try:
    sel, miss = monthly(log, "passed"), monthly(log, "income_missing")
except NotImplementedError:
    sel, miss = U.reference("lab33_selection"), U.reference("lab33_missing")
U.keep("lab33_selection", sel)
U.keep("lab33_missing", miss)
print(sel["rate"].unstack("group").to_string())
U.check(int(sel["n"].sum()) == len(log), "every application is counted once")

# %% [markdown]
# **Look at** non-Saudi applicants: about 80 men and 105 women a month, so a month's rate moves by several
# points by chance alone. Women, Saudi, about 750 a month, barely move.

# %% [markdown]
# ## 3 · Apply two trigger rules and find when each fires (6')
#
# - **Rule A**: a month's selection rate is more than 5 points below the group's baseline.
# - **Rule B**: the selection rate of the last two months together has an interval entirely below the
#   baseline's interval.
#
# ✏️ **Exercise** · Write `rule_b(log, group, i)`: does Rule B fire for `group` in month number `i` (0 to 11)?

# %%
def baseline(log, group, column="passed"):
    b = log[(log["group"] == group) & log["month"].isin(BASE)]
    k, n = int(b[column].sum()), len(b)
    return k / n, *U.wilson(k, n)

def rule_a(log, group, i) -> bool:
    rate, _, _ = baseline(log, group)
    return bool(sel.loc[(MONTHS[i], group), "rate"] < rate - 0.05)

def rule_b(log, group, i) -> bool:
    # BEGIN SOLUTION
    if i == 0:
        return False
    _, lo, _ = baseline(log, group)
    x = log[(log["group"] == group) & log["month"].isin(MONTHS[i - 1:i + 1])]
    return bool(U.wilson(int(x["passed"].sum()), len(x))[1] < lo)
    # END SOLUTION

# %%
CHANGE = "2026-02"  # what the fund learnt later: a new upload form, from this month, lost income documents
def score_rule(rule) -> dict:
    fired = [(g, MONTHS[i]) for g in GROUPS for i in range(12) if rule(log, g, i)]
    true = [f for f in fired if f[0] == "women, non-Saudi" and f[1] >= CHANGE]
    first = min((m for _, m in true), default=None)
    return {"fired": len(fired), "false_alarms": len(fired) - len(true), "first_true": first,
            "alarms": [f"{g} {m}" for g, m in fired]}

try:
    rules = {"A: one month, 5 points": score_rule(rule_a), "B: two months, intervals": score_rule(rule_b)}
except NotImplementedError:
    rules = U.reference("lab33_rules")
U.keep("lab33_rules", rules)
for k, v in rules.items():
    print(k, {x: v[x] for x in ("fired", "false_alarms", "first_true")})
U.check(rules["A: one month, 5 points"]["false_alarms"] > rules["B: two months, intervals"]["false_alarms"],
        "the interval rule raises fewer false alarms")
U.check(rules["B: two months, intervals"]["first_true"] is not None, "and it still catches the change")

# %% [markdown]
# **Look at** the inputs too. The missing-income share of non-Saudi women jumps in the month the form
# changed, before any selection rule can be sure. A review that reads inputs beside outputs finds the
# cause sooner.

# %%
print(miss["rate"].unstack("group")["women, non-Saudi"].to_string())

# %% [markdown]
# ## 4 · Error rates by group from the audit sample, by quarter (5')
#
# Selection rates say who is passed; only the audit sample says who was wrongly declined.
#
# ✏️ **Exercise** · Write `audited_fnr(log)`: per quarter and group, eligible applicants in the audit
# sample, the false negative rate and its interval.

# %%
QUARTER = {m: f"Q{i // 3 + 1}" for i, m in enumerate(MONTHS)}

def audited_fnr(log: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    a = log[(log["audit_sample"] == 1) & (log["reviewed_eligible"] == 1)].assign(quarter=lambda d: d["month"].map(QUARTER))
    g = a.groupby(["quarter", "group"]).agg(eligible=("passed", "size"), passed=("passed", "sum"))
    g["fn"] = g["eligible"] - g["passed"]
    g["fnr"] = g["fn"] / g["eligible"]
    g[["lo", "hi"]] = [U.wilson(int(k), int(n)) for k, n in zip(g["fn"], g["eligible"])]
    return g.round(3)
    # END SOLUTION

# %%
try:
    fnr = audited_fnr(log)
except NotImplementedError:
    fnr = U.reference("lab33_fnr")
U.keep("lab33_fnr", fnr)
print(fnr[["eligible", "fnr", "lo", "hi"]].unstack("group")["fnr"].to_string())
nsw = fnr.xs("women, non-Saudi", level="group")
print(nsw[["eligible", "fnr", "lo", "hi"]].to_string())
U.check(nsw.loc["Q4", "lo"] > nsw.loc["Q1", "hi"], "by the last quarter the misses of non-Saudi women have risen beyond doubt")

# %% [markdown]
# ## 5 · Size the audit sample and write the training note (5')
#
# The Wilson interval's half-width shrinks with the square root of the count. About half of the audited
# applications are eligible.
#
# ✏️ **Exercise** · Write `per_month(target, p)`: the audit sample per group per month that gives a
# quarterly FNR interval no wider than ± `target` around a rate `p`.

# %%
def per_month(target: float, p: float = 0.25) -> int:
    # BEGIN SOLUTION
    for n in range(10, 2000):
        lo, hi = U.wilson(round(p * n), n)
        if (hi - lo) / 2 <= target:
            return int(np.ceil(n / 0.5 / 3))  # n eligible a quarter; half the sample is eligible; three months
    return -1
    # END SOLUTION

# %%
try:
    sizes = {f"plus or minus {int(t * 100)} points": per_month(t) for t in (0.10, 0.05)}
except NotImplementedError:
    sizes = U.reference("lab33_sizes")
U.keep("lab33_sizes", sizes)
print("audit sample per group per month:", sizes)

training = {
    "intended use": "the score orders the officer's queue; the officer decides every application",
    "per-group limits": "misses eligible non-Saudi women more often than others; worse when income is missing",
    "do not rely on it": "when income is missing, for household types it rarely saw, or after a form or rule changes",
    "what to report": "any application the officer thinks the score got wrong, through the fund's feedback form",
}
U.check(all(len(v.split()) >= 6 for v in training.values()), "each line of the training note says something concrete")
pd.Series(training).to_csv(U.out("lab33") / "training_note.csv", header=["note"])
pd.DataFrame(rules).T.to_csv(U.out("lab33") / "trigger_rules.csv")
fnr.to_csv(U.out("lab33") / "audited_fnr.csv")

# %% [markdown]
# **Edit** the training note: it is yours, and it is what the officers read. Keep it to what changes their
# decisions; the design of the officers' review itself is outside this lab (depth: DS-207).

# %% [markdown]
# ## ✱ Stretch · The smallest audit sample that still detects the change
#
# Draw a smaller sample from the audited rows of each month (say 20 per group) and recompute the
# quarterly FNR of non-Saudi women. Does Q4's interval still sit above Q1's?

# %%
audited = log[log["audit_sample"] == 1]
small = pd.concat([log[log["audit_sample"] == 0],
                   audited.groupby(["month", "group"]).sample(n=20, random_state=U.SEED)])
try:
    print(audited_fnr(small).xs("women, non-Saudi", level="group")[["eligible", "fnr", "lo", "hi"]])
except NotImplementedError:
    print("write audited_fnr() in task 4 first; the stretch reuses it")

# %% [markdown]
# ## Check yourself
#
# 1. Rule A fired in several months before the change. Why, and why does Rule B not?
# 2. Why must the audit sample be drawn by lot and not from the applications the officers chose to review?
# 3. The missing-income share jumped in February. Which review should read it, and who acts?
#
# <details><summary>Answers</summary>
#
# 1. With only about 80 or 105 applications in a group, chance moves a month's rate by several points; Rule B pools two months and compares intervals, so chance alone rarely crosses it.
# 2. Only a random sample estimates the error rate of everyone the model scored; a chosen sample tells you about the chosen.
# 3. The monthly review, which reads inputs beside outputs; the modelling lead investigates and the director decides whether the score keeps its use while the form is fixed.
# </details>
#
# **Carry forward.** `artifacts/lab33/` holds the trigger rules, the audited error rates and the training note: LO5 evidence.
