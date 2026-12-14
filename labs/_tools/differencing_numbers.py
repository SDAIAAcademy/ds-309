"""Compute every number on the slides about differencing (Day 2, Session 3) and about
inspections that follow a score (Day 3, Session 3).

    uv run python _tools/differencing_and_feedback.py

Part A reads data/applicants.csv.gz: two cumulative dashboard refreshes, a week apart, and what
their difference discloses; then the same pair released with differential privacy (OpenDP).
Part B is a simulation with a fixed seed: household verification visits chosen by a score that is
retrained on its own findings, beside a sample of visits drawn by lot.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
os.chdir(LABS)
sys.path.insert(0, str(LABS))

import numpy as np
import opendp.prelude as dp
import yusr as U

dp.enable_features("contrib")


# ---------------------------------------------------------------- A. differencing
def part_a() -> None:
    apps = U.load("applicants.csv.gz")
    apps["approved"] = apps["officer_decision"] == "approved"
    cut = "2026-06-22"  # first refresh: applications up to 21 June; second: up to 29 June
    first = apps[apps["application_date"] < cut].groupby("district").agg(
        applications=("approved", "size"), approved=("approved", "sum"))
    second = apps.groupby("district").agg(applications=("approved", "size"), approved=("approved", "sum"))
    diff = second - first.reindex(second.index, fill_value=0)

    print("A1 · the week of 22 to 29 June, districts with exactly one new application")
    one = diff[diff["applications"] == 1]
    for d, row in one.iterrows():
        print(f"   {d}: applications {first.loc[d, 'applications']} -> {second.loc[d, 'applications']}, "
              f"approved {first.loc[d, 'approved']} -> {second.loc[d, 'approved']}")
    smallest_cell = int(min(first["approved"].min(), second["approved"].min()))
    print(f"   smallest approved cell in either refresh: {smallest_cell} (a rule 'suppress below 5' removes nothing)")

    # a differencing audit before the second refresh: new approvals per district between 1 and 4
    small = diff[(diff["approved"] >= 1) & (diff["approved"] <= 4)]
    zero_with_new = diff[(diff["approved"] == 0) & (diff["applications"].between(1, 4))]
    print(f"A2 · differencing audit of the second refresh against the first: {len(small)} of {len(diff)} districts "
          f"gain 1 to 4 approvals; {len(zero_with_new)} gain 1 to 4 applications and no approval")

    # the same two refreshes released with differential privacy, 0.5 per refresh
    eps = 0.5
    meas = dp.m.make_laplace(dp.atom_domain(T=int), dp.absolute_distance(T=int), scale=1.0 / eps)
    spent = meas.map(d_in=1)
    # exact, not simulated: discrete Laplace noise of scale 1/eps on each refresh (the library's
    # mechanism); the noisy difference is truth + X with X = N1 - N2
    k = np.arange(-200, 201)
    pmf = np.exp(-np.abs(k) * eps)
    pmf /= pmf.sum()
    diff_pmf = np.convolve(pmf, pmf[::-1])  # X on -400..400
    xs = np.arange(-400, 401)
    # guess 'approved' when the noisy difference is 1 or more: right when X >= 0 (approved) or X <= 0 (declined)
    right_approved = float(diff_pmf[xs >= 0].sum())
    right_declined = float(diff_pmf[xs <= 0].sum())
    acc = (right_approved + right_declined) / 2
    bound = np.exp(2 * spent) / (1 + np.exp(2 * spent))
    one = meas(108)  # one draw, to show the library releases whole numbers
    print(f"A3 · each refresh at epsilon {spent:g}; the pair spends {2 * spent:g} (same applicants: sequential); "
          f"one noisy draw of 108: {one}")
    print(f"   attacker's best simple guess right {acc:.1%} of the time, against 100% on exact counts; "
          f"the guarantee caps any guess at {bound:.1%}")


# ---------------------------------------------------------------- B. feedback loop
def wilson(k, n):
    lo, hi = U.wilson(int(k), int(n))
    return f"{k / n:.1%} ({lo:.1%} to {hi:.1%})"


VISITS, LOT, ROUNDS = 400, 300, 3
RATES = {"large": 0.04, "smaller": 0.07}  # simulated: smaller households misstate more often


def simulate(large, rng):
    """Three rounds. Returns per round and group: visits, finds; and the pooled lot sample."""
    n = len(large)
    true_rate = np.where(large, RATES["large"], RATES["smaller"])
    spread = lambda: np.exp(rng.normal(0, 0.5, n))  # everything else the score sees in a file
    # round 1: the old checklist rates large households 1.5 times as likely to misstate
    score = np.where(large, 0.06, 0.04) * spread()
    rounds, lot_all = [], {"large": [0, 0], "smaller": [0, 0]}
    for _ in range(ROUNDS):
        misstated = rng.random(n) < true_rate
        visited = np.zeros(n, bool)
        visited[np.argsort(-score)[:VISITS]] = True
        lot = np.zeros(n, bool)
        lot[rng.choice(n, LOT, replace=False)] = True  # by lot from every file, whatever its score
        found = misstated & visited
        row = {}
        for name, g in (("large", large), ("smaller", ~large)):
            row[name] = (int((visited & g).sum()), int((found & g).sum()))
            lot_all[name][0] += int((misstated & lot & g).sum())
            lot_all[name][1] += int((lot & g).sum())
        rounds.append(row)
        # retraining: the label is 'a find', and every file nobody visited counts as clean
        score = np.where(large, (found & large).sum() / large.sum(), (found & ~large).sum() / (~large).sum()) * spread()
    return rounds, lot_all


def part_b() -> None:
    apps = U.load("applicants.csv.gz")
    year = apps[(apps["officer_decision"] == "approved") & apps["application_date"].between("2025-01-01", "2025-12-31")]
    large = (year["household_size"] >= 7).to_numpy()
    print(f"B0 · {len(large):,} files approved in 2025: {large.sum():,} households of seven or more, {(~large).sum():,} smaller")
    print(f"   simulated misstatement rates: {RATES}; {VISITS} visits a round by the score, {LOT} by lot")

    rounds, lot_all = simulate(large, np.random.default_rng(U.SEED + 3001))
    for r, row in enumerate(rounds, 1):
        parts = []
        for name, (v, k) in row.items():
            files = large.sum() if name == "large" else (~large).sum()
            parts.append(f"{name}: {v} visits, {k} finds, " + (f"{k / v:.1%} per visit" if v else "no visit")
                         + f", {1000 * k / files:.1f} finds per 1,000 files")
        print(f"B{r} · round {r}: " + " | ".join(parts))
    print("B4 · visits drawn by lot, three rounds pooled: "
          + " | ".join(f"{k}: {v[1]} files, {wilson(v[0], v[1])}" for k, v in lot_all.items()))

    reps, share3, lot_l, lot_s, cover = 500, [], [], [], 0
    rng = np.random.default_rng(U.SEED + 3002)
    for _ in range(reps):
        rr, la = simulate(large, rng)
        share3.append(rr[-1]["large"][0] / VISITS)
        lot_l.append(la["large"][0] / la["large"][1])
        lot_s.append(la["smaller"][0] / la["smaller"][1])
        lo, hi = U.wilson(*la["smaller"])
        cover += lo <= RATES["smaller"] <= hi
    share3 = np.array(share3)
    print(f"B5 · over {reps} simulations: round-3 visits to large households {share3.mean():.0%} on average, "
          f"over 90% in {np.mean(share3 > 0.9):.0%} of runs; lot estimate large {np.mean(lot_l):.1%}, smaller {np.mean(lot_s):.1%}; "
          f"lot interval for smaller holds the true rate in {cover / reps:.0%} of runs")


if __name__ == "__main__":
    part_a()
    part_b()
