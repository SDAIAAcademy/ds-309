# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.2 · Five releases, five controls
#
# Day 1 · Session 2 (Release controls: guarantee and cost) · 25 min.
#
# Five requests for the applicant data of a public housing support fund (the case organisation) are on
# the data protection officer's desk. Each can be met with a different control, and each control
# guarantees something different and costs the analysis something different. You match each release to
# the control whose guarantee fits its use, measure what one control costs on the fund's own tables,
# add what each release needs around the data, and name the risk that remains.
#
# **Reference state.** `data/applicants.csv.gz`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the five releases and what each user needs (3')
# - [ ] 2 · Match each release to a control and its guarantee (7')
# - [ ] 3 · Price aggregation: the cells a threshold of 10 removes from three tables (6')
# - [ ] 4 · Add the agreement, setting and output check each release needs (5')
# - [ ] 5 · State the residual risk of each choice (4')
# - [ ] ✱ Stretch · Rewrite the researcher's request so that it asks for the minimum necessary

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

import pandas as pd
import fund as U

# %% [markdown]
# ## 1 · Read the five releases and what each user needs (3')
#
# | Release | Who uses it | What they need from it |
# |---|---|---|
# | R1 | the fund's analysts | follow the same applicant across three years of applications |
# | R2 | an approved university study | row-level records of household size, income and approval |
# | R3 | readers of the annual report | approved applicants per region and nationality, once a year |
# | R4 | the public | applicants per district on a dashboard, refreshed every month |
# | R5 | the developers of the new case system | a copy of the applicant table whose identifiers pass the system's validators and still join to the payments table |

# %%
apps = U.load("applicants.csv.gz")
RELEASES = {
    "R1": "Fund analysts follow the same applicant across three years",
    "R2": "Row-level records for an approved university study",
    "R3": "Approved applicants per region and nationality in the annual report",
    "R4": "Applicants per district on a public dashboard, refreshed monthly",
    "R5": "A copy of the applicant table for testing the new case system",
}
CONTROLS = ["pseudonymisation", "de-identification", "aggregation", "differential privacy", "format-preserving masking"]
print(len(apps), "applications;", (apps["officer_decision"] == "approved").sum(), "approved")

# %% [markdown]
# ## 2 · Match each release to a control and its guarantee (7')
#
# | Control | What it guarantees | What it costs |
# |---|---|---|
# | pseudonymisation | direct identifiers replaced by a code; nothing against linkage | almost nothing; still personal data |
# | de-identification | each record shares its quasi-identifiers with at least k − 1 others | detail and suppressed rows (Lab 2.1) |
# | aggregation | no row-level data; no cell below a threshold | the small cells, and row-level analysis |
# | differential privacy | a bound, epsilon, on what any one person changes in a release | noise in every count (Lab 2.2) |
# | format-preserving masking | real identifiers replaced by keyed look-alikes that keep format and joins | a key to guard; still personal data (Lab 2.4) |
#
# ✏️ **Exercise** · Complete `match()`: release → `(control, guarantee it gives this user, cost to this user)`.

# %%
def match() -> dict:
    # BEGIN SOLUTION
    return {
        "R1": ("pseudonymisation", "the same code follows one applicant; names and numbers are not in the analysts' view",
               "none to the analysis"),
        "R2": ("de-identification", "every record shares birth band, gender and place with at least four others",
               "birth date in five-year bands and a few hundred rows suppressed"),
        "R3": ("aggregation", "no row leaves and no published cell is below ten",
               "none at region and nationality, where no cell is below ten"),
        "R4": ("differential privacy", "each monthly count changes by a bounded amount whether or not one person applied",
               "a mean error of about two applicants per district at epsilon 0.5"),
        "R5": ("format-preserving masking", "no real identifier in the test system, while validators pass and joins hold",
               "a key to guard; names and dates need their own treatment"),
    }
    # END SOLUTION

# %%
try:
    matched = match()
except NotImplementedError:
    matched = {k: tuple(v) for k, v in U.reference("lab12_match").items()}
U.keep("lab12_match", matched)
key = {"R1": "pseudonymisation", "R2": "de-identification", "R3": "aggregation", "R4": "differential privacy",
       "R5": "format-preserving masking"}
U.check(all(matched[k][0] == v for k, v in key.items()), "each release has the control whose guarantee fits its use")
U.check(all(len(g.split()) >= 4 and len(c.split()) >= 2 for _, g, c in matched.values()),
        "each row states a guarantee and a cost in words")

# %% [markdown]
# ## 3 · Price aggregation: the cells a threshold of 10 removes from three tables (6')
#
# A threshold rule publishes a count only when it is at least 10. Its cost depends on how finely the
# table is cut, and on whom the small cells describe.
#
# ✏️ **Exercise** · Write `price(df, by, threshold)`: the number of cells, the cells below the
# threshold, and the approved applicants who disappear with them.

# %%
approved = apps[apps["officer_decision"] == "approved"]
TABLES = {"region x nationality": ["region", "nationality"],
          "district x nationality": ["district", "nationality"],
          "district x gender x nationality": ["district", "gender", "nationality"]}

def price(df: pd.DataFrame, by: list, threshold: int = 10) -> dict:
    # BEGIN SOLUTION
    t = df.groupby(by).size()
    small = t[t < threshold]
    return {"cells": int(len(t)), "small_cells": int(len(small)), "people_lost": int(small.sum()),
            "share_lost": round(float(small.sum() / t.sum()), 4)}
    # END SOLUTION

# %%
try:
    prices = {name: price(approved, by) for name, by in TABLES.items()}
except NotImplementedError:
    prices = U.reference("lab12_price")
U.keep("lab12_price", prices)
print(pd.DataFrame(prices).T.to_string())
U.check(prices["region x nationality"]["small_cells"] == 0, "the annual report's table loses nothing")
U.check(prices["district x gender x nationality"]["small_cells"] > prices["district x nationality"]["small_cells"],
        "every extra cut costs more cells")

# %%
fine = approved.groupby(TABLES["district x gender x nationality"]).size().rename("n").reset_index()
fine["lost"] = fine["n"].where(fine["n"] < 10, 0)
who = fine.groupby(["gender", "nationality"])[["n", "lost"]].sum()
who["share_lost"] = (who["lost"] / who["n"]).round(3)
print(who)

# %% [markdown]
# **Look at** who disappears. The suppressed cells are all non-Saudi applicants: the smallest groups,
# which are the groups a fairness analysis most needs to see. A cost that looks small overall
# (under 1% of applicants) is not small for them.

# %% [markdown]
# ## 4 · Add the agreement, setting and output check each release needs (5')
#
# A control treats the data; the rest of the release is around it: who may use it, where, under which
# agreement, and how outputs are checked before they leave (the Five Safes: projects, people,
# settings, data, outputs).
#
# ✏️ **Exercise** · Complete `around()`: release → at least two things the release needs besides the control.

# %%
def around() -> dict:
    # BEGIN SOLUTION
    return {
        "R1": ["the key held by the data protection officer, apart from the analysts",
               "access limited to the fund's analysts on the fund's servers"],
        "R2": ["a sharing request through the university with its written approval",
               "an agreement that forbids linking and sets retention and destruction",
               "outputs checked for small cells before publication"],
        "R3": ["a check of the new table against every table published before (differencing)",
               "the threshold rule written down and applied the same way every year"],
        "R4": ["a yearly privacy budget and a record of what each refresh spends",
               "the counts released only through the dashboard, not as exact files"],
        "R5": ["the masking key held outside the test environment",
               "an output filter on everything the test system exports"],
    }
    # END SOLUTION

# %%
try:
    needs = around()
except NotImplementedError:
    needs = U.reference("lab12_around")
U.keep("lab12_around", needs)
U.check(all(len(v) >= 2 for v in needs.values()), "every release needs at least two things besides its control")
U.check(any("differenc" in n or "published before" in n for n in needs["R3"]),
        "the annual table is checked against earlier tables")

# %% [markdown]
# ## 5 · State the residual risk of each choice (4')
#
# ✏️ **Exercise** · Complete `residual()`: release → the risk that remains, in a few words.

# %%
def residual() -> dict:
    # BEGIN SOLUTION
    return {
        "R1": "still personal data: the key reverses it and the quasi-identifiers still link",
        "R2": "uniform classes reveal an attribute; outside knowledge beyond the chosen fields",
        "R3": "differencing against other published tables recovers small groups",
        "R4": "noise hides small districts' real changes; the budget is spent again every month",
        "R5": "rare combinations of fields stay recognisable after the identifiers are masked",
    }
    # END SOLUTION

# %%
try:
    left = residual()
except NotImplementedError:
    left = U.reference("lab12_residual")
U.keep("lab12_residual", left)
U.check(all(len(r.split()) >= 4 for r in left.values()), "each choice names its residual risk")
table = pd.DataFrame([(k, RELEASES[k], *matched[k], "; ".join(needs[k]), left[k]) for k in RELEASES],
                     columns=["release", "described", "control", "guarantee", "cost", "around", "residual"])
table.to_csv(U.out("lab12") / "decision_table.csv", index=False)
print(table[["release", "control", "cost", "residual"]].to_string(index=False))

# %% [markdown]
# ## ✱ Stretch · The minimum necessary
#
# The researcher's request asks for "the applicant table without names". Rewrite it in three lines: the
# question, the fields with their form, and what she will not receive.

# %% [markdown]
# ## Check yourself
#
# 1. Which control gives a guarantee that does not depend on what an attacker already knows?
# 2. R3 loses no cell at region and nationality. Why can it still need a check before publication?
# 3. Why is the masked test copy of R5 still personal data?
#
# <details><summary>Answers</summary>
#
# 1. Differential privacy: its bound holds whatever the attacker knows. k holds only for the fields chosen as quasi-identifiers.
# 2. Another table already published (by district, or the year before) can be subtracted from it to recover a small group (Session 2.3).
# 3. The key reverses the masking, and the fields left beside the masked identifiers can still single people out.
# </details>
#
# **Carry forward.** `artifacts/lab12/decision_table.csv` is the LO1 evidence for your portfolio.
