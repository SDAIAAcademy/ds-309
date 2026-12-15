# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "opendp>=0.16"]
# ///
# %% [markdown]
# # Lab 2.3 · Attack the minimum-group rule
#
# Day 2 · Session 3 (Differencing attacks on minimum-group rules) · 25 min.
#
# A public housing support fund (the case organisation) plans a statistics service for researchers:
# ask for the number of approved applicants in any group you can describe, and the service answers
# only when the group has at least 10 applicants. The rule looks safe: no answer is about fewer than
# ten people. You attack it with pairs of allowed queries, measure how often the attack recovers an
# applicant's decision, then add two defences, an audit of overlapping queries and noise, and attack
# again.
#
# **Reference state.** `data/applicants.csv.gz`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Query the service and read its minimum-group rule (3')
# - [ ] 2 · Recover one applicant's decision with a pair of queries (6')
# - [ ] 3 · Run the attack on twenty targets and count the successes (5')
# - [ ] 4 · Add an audit that refuses overlapping queries, and attack again (6')
# - [ ] 5 · Answer with noise and measure the attacker's accuracy (5')
# - [ ] ✱ Stretch · Pad the target with a large group (a tracker) and see whether the overlap audit still catches it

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
import opendp.prelude as dp
import fund as U

dp.enable_features("contrib")
MIN_GROUP = 10
TRIALS = U.pick(200, 40)

# %% [markdown]
# ## 1 · Query the service and read its minimum-group rule (3')
#
# A query is a condition on the applicant table. The service counts the applicants who match and
# the approved among them, and refuses when fewer than 10 match.

# %%
apps = U.load("applicants.csv.gz")
for col in ("district", "gender", "nationality"):
    apps[col] = apps[col].astype("category")  # faster comparisons
approved = (apps["officer_decision"] == "approved").to_numpy()

class Service:
    """Answers (applicants, approved) for a condition; refuses groups below the minimum."""
    def __init__(self, min_group: int = MIN_GROUP):
        self.min_group, self.answered, self.refused = min_group, [], 0

    def allow(self, rows: np.ndarray) -> bool:
        return rows.sum() >= self.min_group

    def ask(self, rows: np.ndarray):
        rows = np.asarray(rows, bool)
        if not self.allow(rows):
            self.refused += 1
            return None
        self.answered.append(rows)
        return int(rows.sum()), int(approved[rows].sum())

svc = Service()
print("district DG-05:", svc.ask(apps["district"] == "DG-05"))
print("non-Saudi women in DG-05 aged over 60:",
      svc.ask((apps["district"] == "DG-05") & (apps["gender"] == "F") & (apps["nationality"] == "Non-Saudi")
              & (apps["birth_date"] < "1966-01-01")))

# %% [markdown]
# ## 2 · Recover one applicant's decision with a pair of queries (6')
#
# The attacker knows a neighbour's district, gender and birth date, and that the neighbour applied.
# Both queries below describe at least 10 people, so the service answers both.
#
# ✏️ **Exercise** · Write `pair_attack(service, target)`: ask for the target's district, then for the
# same district without anyone of the target's gender and birth date; return the difference in approved.

# %%
def pair_attack(service, target) -> int | None:
    # BEGIN SOLUTION
    district = apps["district"] == target["district"]
    same = (apps["gender"] == target["gender"]) & (apps["birth_date"] == target["birth_date"])
    a = service.ask(district)
    b = service.ask(district & ~same)
    if a is None or b is None:
        return None
    return a[1] - b[1]
    # END SOLUTION

# %%
key = apps.groupby(["district", "gender", "birth_date"])["applicant_id"].transform("size")
unique_rows = apps[key == 1]
targets = unique_rows.sample(20, random_state=U.SEED)
first = targets.iloc[0]
try:
    guess = pair_attack(Service(), first)
except NotImplementedError:
    guess = U.reference("lab23_first")["guess"]
U.keep("lab23_first", {"guess": guess, "truth": first["officer_decision"]})
print(f"{first['district']}, {first['gender']}, born {first['birth_date']}: difference {guess}, "
      f"decision {first['officer_decision']}")
U.check(guess == int(first["officer_decision"] == "approved"), "the pair recovers the decision exactly")

# %% [markdown]
# ## 3 · Run the attack on twenty targets and count the successes (5')

# %%
def attack_all(make_service, attack) -> dict:
    right = refused = 0
    for _, t in targets.iterrows():
        d = attack(make_service(), t)
        if d is None:
            refused += 1
        elif int(d >= 1) == int(t["officer_decision"] == "approved"):
            right += 1
    return {"right": right, "refused": refused, "of": len(targets)}

try:
    plain = attack_all(Service, pair_attack)
except NotImplementedError:
    plain = U.reference("lab23_plain")
U.keep("lab23_plain", plain)
print("minimum-group rule only:", plain)
U.check(plain["right"] == 20, "every decision recovered, and every query passed the rule")

# %% [markdown]
# ## 4 · Add an audit that refuses overlapping queries, and attack again (6')
#
# The audit compares each new query with every query already answered. If the two differ by fewer
# than 10 people (but more than none), the new query is refused.
#
# ✏️ **Exercise** · Complete `AuditedService.allow(rows)`.

# %%
class AuditedService(Service):
    def allow(self, rows: np.ndarray) -> bool:
        if rows.sum() < self.min_group:
            return False
        # BEGIN SOLUTION
        for earlier in self.answered:
            for gap in ((rows & ~earlier).sum(), (earlier & ~rows).sum()):
                if 0 < gap < self.min_group:
                    return False
        return True
        # END SOLUTION

# %%
try:
    audited = attack_all(AuditedService, pair_attack)
except NotImplementedError:
    audited = U.reference("lab23_audited")
U.keep("lab23_audited", audited)
print("with the overlap audit:", audited)
U.check(audited["right"] < 20 and audited["refused"] == 20, "the audit refuses the second query of every pair")

# %% [markdown]
# **What the audit costs.** An analyst asks ordinary questions: approved applicants per district, then
# per district and nationality. Count how many of these 177 honest queries the audit refuses.

# %%
honest = AuditedService()
queries = [apps["district"] == d for d in sorted(apps["district"].unique())]
queries += [(apps["district"] == d) & (apps["nationality"] == n)
            for d in sorted(apps["district"].unique()) for n in ("Saudi", "Non-Saudi")]
try:
    answers = [honest.ask(q) for q in queries]
    cost = {"queries": len(queries), "refused": sum(a is None for a in answers)}
except NotImplementedError:
    cost = U.reference("lab23_cost")
U.keep("lab23_cost", cost)
print("honest queries refused by the audit:", cost)

# %% [markdown]
# ## 5 · Answer with noise and measure the attacker's accuracy (5')
#
# Instead of refusing, the service adds discrete Laplace noise to every approved count, at epsilon 0.5
# per answer (scale 2), and answers the same query with the same noisy number every time.
#
# ✏️ **Exercise** · Write `noisy_difference(a, b, measure)`: the attacker's difference when the
# service releases each of the two exact approved counts `a` and `b` through `measure`.

# %%
NOISE = dp.m.make_laplace(dp.atom_domain(T=int), dp.absolute_distance(T=int), scale=2.0)
print("epsilon per answer:", NOISE.map(d_in=1))

def noisy_difference(a: int, b: int, measure=NOISE) -> int:
    # BEGIN SOLUTION
    return measure(a) - measure(b)
    # END SOLUTION

# %%
def exact_pair(target) -> tuple:
    district = (apps["district"] == target["district"]).to_numpy()
    same = ((apps["gender"] == target["gender"]) & (apps["birth_date"] == target["birth_date"])).to_numpy()
    return int(approved[district].sum()), int(approved[district & ~same].sum())

pairs = [(exact_pair(t), int(t["officer_decision"] == "approved")) for _, t in targets.iterrows()]
try:
    hits = [int(noisy_difference(a, b) >= 1) == truth for _ in range(TRIALS) for (a, b), truth in pairs]
    noisy = {"accuracy": round(float(np.mean(hits)), 3), "guesses": len(hits)}
except NotImplementedError:
    noisy = U.reference("lab23_noisy")
U.keep("lab23_noisy", noisy)
print("attacker's accuracy against noisy answers:", noisy, "(a coin gives 0.5)")
U.check(0.5 <= noisy["accuracy"] < 0.65, "noise brings the attacker close to a coin")
pd.DataFrame([("minimum-group rule", plain["right"] / 20, 0), ("rule and overlap audit", audited["right"] / 20, cost["refused"]),
              ("noise at epsilon 0.5", noisy["accuracy"], 0)],
             columns=["defence", "attacker right", "honest queries refused"]).to_csv(U.out("lab23") / "defences.csv", index=False)

# %% [markdown]
# **Look at** the three rows. The rule alone stops nothing. The audit stops the pair but refuses
# honest queries too, and it must keep every answer ever given, to every user. Noise needs no history
# of queries, but every answer is off by a few applicants, and repeated questions must return the
# same answer or be charged to a budget (DS-405).

# %% [markdown]
# ## ✱ Stretch · A tracker
#
# Pad the target with a large group T (all men, say). Then
# `approved(target or T) + approved(target or not T) − approved(everyone) = approved(target)`, and
# none of the three queries differs from another by fewer than 10 people.

# %%
def tracker(service, target) -> int | None:
    me = ((apps["district"] == target["district"]) & (apps["gender"] == target["gender"])
          & (apps["birth_date"] == target["birth_date"])).to_numpy()
    big = (apps["gender"] == "M").to_numpy()
    answers = [service.ask(me | big), service.ask(me | ~big), service.ask(np.ones(len(apps), bool))]
    if any(a is None for a in answers):
        return None
    return answers[0][1] + answers[1][1] - answers[2][1]

try:
    print("tracker against the overlap audit:", attack_all(AuditedService, tracker))
except NotImplementedError:
    print("write AuditedService.allow() in task 4 first; the stretch runs the tracker against it")

# %% [markdown]
# ## Check yourself
#
# 1. Both queries of a pair describe more than 200 people. Why does the rule not protect the target?
# 2. The audit refuses some honest queries. Which ones, and why?
# 3. Why must the noisy service return the same answer when the same query is asked again?
#
# <details><summary>Answers</summary>
#
# 1. The rule checks each answer alone; the disclosure is in the difference between two answers, which describes one person.
# 2. Queries whose difference from an earlier answer is a small group: a district's total after its Saudi count, when its non-Saudi group is below ten.
# 3. Otherwise the attacker asks a hundred times and averages the noise away; fixed answers, or a charge for every repeat, stop that.
# </details>
#
# **Carry forward.** `artifacts/lab23/defences.csv` is LO3 evidence: what each defence stops and what it costs.
