# Changes

## 2027.2.0 (2026-11-24)

- Added: disclosure by differencing two exact releases that overlap, and how to choose a defence (a differencing audit before an exact release, or noise with every release on one ledger), `differencing` and `differencing-defence` (day 2, session 3); stretch 2 of lab 2.3 subtracts two exact tables that overlap and charges both noisy tables to the ledger.
- Added: a feedback loop in which visits follow the score that was retrained on earlier visits, read from finds per file against finds per visit, and the sample drawn by lot kept beside it, `visits-follow-scores` and `audit-by-lot` (day 3, session 3); stretch 2 of lab 3.3 estimates the misses of the auto-declines from a sample drawn by lot.
- Added: two practice questions, `q-privacy-25` and `q-fairness-26`.
- Added: `labs/_tools/differencing_and_feedback.py`, which computes every number on the new slides.
- Tightened: `ledger` (day 2) and `evidence-f4-f5` (day 3) lose one line each to keep the sessions at their length.
