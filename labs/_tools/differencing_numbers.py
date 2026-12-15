"""Compute the numbers on the slide about two dashboard refreshes (Day 2, Session 3).

    uv run python _tools/differencing_numbers.py

Reads data/applicants.csv.gz: two cumulative dashboard refreshes, a week apart, and what their
difference discloses; then the same pair released with differential privacy (OpenDP). The other
numbers of the session come from Lab 2.3.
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
import fund as U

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


if __name__ == "__main__":
    part_a()
