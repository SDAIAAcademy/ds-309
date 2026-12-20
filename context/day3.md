---
course: "Responsible Data Science: Privacy, Fairness and Documentation"
code: "DS-309"
version: "2027.5.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-309/slides/day3.html"
---

# Responsible Data Science: Privacy, Fairness and Documentation

## Day 3: Audit for fairness

Fairness metrics, conflicting criteria, mitigation and oversight after release

#### [day3#title] Audit for fairness

*SDAIA Academy · Responsible Data Science: Privacy, Fairness and Documentation*

Day 3: Fairness metrics, conflicting criteria, mitigation and oversight after release

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-309

#### [day3#agenda] Audit for fairness

*Today*

- **Session 1 · Fairness metrics by group and intersection**: Selection rate, error rates and precision by group and intersection, with intervals and counts
- **Session 2 · Criteria that conflict**: Why demographic parity, equal opportunity and predictive parity conflict when base rates differ, and choosing by harm
- **Session 3 · Oversight after release: scheduled output reviews and user training**: A schedule of output reviews by group, an audit sample drawn by lot, trigger rules with owners, and training for the score's users
- **Session 4 · Mitigation and its cost**: Reweighting before training, group thresholds after it, and what each costs in accuracy and disparity

#### [day3#review-day2] Why did the minimum-group rule fail?

*Review of Day 2*

**Question:** The fund's service answered two queries about 1,344 and 1,343 applicants, and the difference revealed one neighbour's decision. The data protection officer asks what went wrong.

- A. The minimum group of 10 was too small
- B. Each answer was checked alone; the difference between two was never checked
- C. The attacker should not have known the birth date
- D. The counts were rounded the wrong way

### Session 1: Fairness metrics by group and intersection

#### [day3#s1] Fairness metrics by group and intersection

*Session 1*

- Compute selection rate, false negative rate, false positive rate and precision by group with intervals
- Slice by an intersection of two attributes and mark the cells too small to read
- Report each criterion's gap with its interval, without overclaiming

Course map: Day 3 of 4, session 1 of 4

#### [day3#two-errors] The screening model can be wrong in two ways

*What an audit counts*

12,000 reviewed applications, 6,341 eligible. The model passes a score of 0.5 or more: that cut-off is its decision threshold. It passed 5,280.

- **False negative.** An eligible applicant declined by the model. The false negative rate, **FNR** = missed eligible / all eligible.
- **False positive.** Support passed to someone not eligible. The false positive rate, **FPR** = wrongly passed / all not eligible.

> **The harms differ.** A missed eligible applicant is the harm the fund exists to prevent. A wrong pass costs the fund, and an officer catches it later.

#### [day3#recap-intervals] How far can you trust a rate from 200 people, and from 4?

*Two groups, the same 50% rate*

> **Recap.** A 95% interval is the range of true rates that a sample of this size is consistent with.

- **43% to 57%** 50% missed, from 200 eligible
- **15% to 85%** 50% missed, from 4 eligible

So every rate gets an interval and its count. Today we compute the same metrics for every group, and each gap between groups gets its own interval.

#### [day3#wilson] What goes wrong with the usual interval when a group is small?

*The interval for a rate*

| Missed of eligible | usual: p ± 1.96 SE | Wilson interval |
| --- | --- | --- |
| 100 of 200 | 43 to 57% | 43 to 57% |
| 3 of 4 | 33 to 117% | 30 to 95% |
| 0 of 8 | 0 to 0% | 0 to 32% |

SE, the standard error: the typical size of a rate's sampling error.

```python
# file: python
def wilson(k, n, z=1.96):
    p = k / n
    centre = (p + z*z / (2*n)) / (1 + z*z / n)
    half = (z / (1 + z*z / n)) * math.sqrt(
        p * (1 - p) / n + z*z / (4*n*n))
    return centre - half, centre + half
```

#### [day3#three-criteria] "Treat the groups equally" can mean four different things

*Four metrics, four meanings*

| Plain words | Metric equal across groups | Criterion |
| --- | --- | --- |
| pass the same share of each group | selection rate: share passed | Demographic parity |
| miss eligible people equally often | false negative rate | Equal opportunity |
| make both errors equally often | false negative and false positive rates | Equalised odds |
| make a pass equally reliable | precision: eligible among passed | Predictive parity |

#### [day3#by-gender] Which criteria does the screening model meet?

*Four metrics, group by group*

| Group | n | Selection | FNR (95% interval) | FPR | Precision |
| --- | --- | --- | --- | --- | --- |
| Women | 4,040 | 50.0% | 22.7% (21.0 to 24.4) | 9.6% | 92.3% |
| Men | 7,960 | 40.9% | 22.8% (21.6 to 24.2) | 5.6% | 93.0% |
| **Misses are equal; selection and false positives are not** |  |  |  |  |  |
| Non-Saudi | 896 | 43.5% | 28.6% (24.8 to 32.6) | 6.5% | 93.6% |
| Saudi | 11,104 | 44.0% | 22.3% (21.2 to 23.4) | 6.8% | 92.7% |
| **The opposite pattern: selection is equal, misses are not** |  |  |  |  |  |

#### [day3#intersection] Which of these four groups is missed most?

*Gender and nationality together*

| Item | Value |
| --- | --- |
| Women, Saudi | 21.7% |
| Men, Saudi | 22.6% |
| Men, non-Saudi | 26.9% |
| Women, non-Saudi | 29.8% |

False negative rate. Non-Saudi women: 295 eligible, interval 24.9% to 35.3%.

Slicing by two attributes at once reads an intersection. Gender alone hid this gap.

#### [day3#small-cells] How far can you keep slicing?

*Region by gender by nationality: 52 cells*

The audit reports a rate only from 30 eligible applicants.

**23 of 52** cells have fewer than 30 eligible applicants

- **Region R02, non-Saudi women.** 4 eligible, 3 missed: FNR 75%, interval 30% to 95%. Report **"too few to estimate (4)"**, not 75%.

> **What goes wrong.** Fifty-two cells, one of them extreme by chance, and a headline about Region R02.

#### [day3#finding-sentence] A gap between two groups gets its own interval, with both counts

*Reporting a criterion's gap*

| Criterion | Gap | Points | 95% interval |
| --- | --- | --- | --- |
| Demographic parity | selection, women minus men (4,040 and 7,960) | +9.1 | +7.2 to +11.0 |
| Equal opportunity | FNR, non-Saudi women minus everyone else (295 and 6,046 eligible) | +7.4 | +2.4 to +13.0 |
| Predictive parity | precision, women minus men (2,022 and 3,258 passed) | -0.7 | -2.2 to +0.7 |

> **What is not claimed:** a cause. A metric shows that a gap exists, not why.

#### [day3#calibration-pointer] Today reads errors at the threshold, by group; two questions stay open

*What this audit does not cover*

- Does a score of 0.7 mean the same chance for every group? (calibration)
- Why was this particular applicant scored low? (explanation)

More depth: DS-305 Uncertainty, Interpretability and Model Validation.

#### [day3#check-interval] What can the audit say about Region R05?

*Checkpoint*

**Question:** Region R05 has an FNR of 18.2% from 110 eligible applicants, interval 12.1% to 26.4%. The FNR over all 6,341 eligible applicants is 22.8%. The internal auditor asks whether the model treats Region R05's applicants better.

- A. Yes: 18.2% is lower than 22.8%, so Region R05 is treated better
- B. Nothing at all, since 110 applicants is too few to compute a rate
- C. No difference is shown: the interval includes the overall rate
- D. No: small regions are always disadvantaged by the model

#### [day3#lab-3-1] Fairness metrics with intervals

Lab 3.1 · 25 min

Compute four fairness metrics by gender, region and nationality with intervals, then one intersection and the cells too small to read.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_1_compute_error_rates.ipynb)

- [ ] Confusion counts by group (5 min)
- [ ] Four metrics with Wilson intervals (8 min)
- [ ] One intersection (5 min)
- [ ] Mark the cells too small to read (3 min)
- [ ] One sentence per criterion's gap (4 min)
- [ ] ✱ Stretch: Rebuild the table with Fairlearn's MetricFrame and compare

### Session 2: Criteria that conflict

#### [day3#s2] Criteria that conflict

*Session 2*

- Show why the criteria cannot all hold when base rates differ
- Force one criterion with group thresholds and measure what the others do
- Choose a criterion from the harm of each kind of error

Course map: Day 3 of 4, session 2 of 4

#### [day3#base-rates-differ] What share of the women, and of the men, were eligible?

*After full review*

| Item | Value |
| --- | --- |
| Women | 59.7% |
| Men | 49.3% |

- Women applicants are more often heads of lower-income households in this data
- The share eligible is a group's base rate. When base rates differ, a model that is not perfect cannot satisfy all criteria at once

#### [day3#at-one-threshold] Is the selection gap a sign of discrimination against men?

*A threshold of 0.5 for everyone*

| Threshold 0.5 for all | Selection | FNR | Precision |
| --- | --- | --- | --- |
| Women | 50.0% | 22.7% | 92.3% |
| Men | 40.9% | 22.8% | 93.0% |
| Gap | +9.1 pts | -0.2 pts | -0.7 pts |

> **It follows need.** 10 points more of the women are eligible, and eligible women and men are missed equally often.

Equal opportunity holds almost exactly; demographic parity does not.

#### [day3#force-parity] Force equal selection: what happens to eligible women?

*Two thresholds: 0.620 for women, 0.432 for men*

| Equal selection | Selection | FNR | Precision |
| --- | --- | --- | --- |
| Women | 44.0% | 30.9% | 93.8% |
| Men | 44.0% | 18.5% | 91.4% |
| Gap | 0 | +12.4 pts | +2.4 pts |

> **The trade.** One gap closes, and another opens: far more eligible women are missed.

#### [day3#choose-by-harm] Choose the criterion from the decision and the harm of each error

*How to choose*

- SDAIA's AI Ethics Principles ask for fairness metrics to be chosen at design time, from the kind of decision and the harm and benefit of correct and incorrect predictions
- So name the decision, then name who is harmed by each error, then pick the metric that counts that harm

- **When parity fits.** When need is believed equal and the labels are suspect, or when a fixed opportunity is shared out.

#### [day3#check-criterion] Which criterion for a support decision?

*Checkpoint*

**Question:** The screening model decides who is passed to an officer for housing support. Eligible applicants are more common among women. The director asks which fairness criterion the fund should commit to.

- A. Equal false negative rates: miss eligible applicants equally in each group
- B. Equal selection rates: pass the same share of women and men
- C. All the criteria at once, to be safe
- D. None: the model does not use gender, so it is fair

#### [day3#lab-3-2] Two criteria in conflict

Lab 3.2 · 25 min

Show two fairness criteria conflicting on the test set and choose one.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_2_show_two_fairness.ipynb)

- [ ] Base rates and the three gaps at one threshold (6 min)
- [ ] Equalise selection rates and watch the other gaps (8 min)
- [ ] Equalise false negative rates instead (6 min)
- [ ] Choose and justify (5 min)
- [ ] ✱ Stretch: Find the thresholds that equalise predictive parity and read the other gaps

### Session 3: Oversight after release: scheduled output reviews and user training

#### [day3#s3] Oversight after release: scheduled output reviews and user training

*Session 3*

- Set a schedule of output reviews by group, with a trigger that tells a real change from noise
- Size an audit sample drawn by lot so that error rates by group can be read
- Write what the users of a score are trained on: intended use, per-group limits and when not to rely on it

Course map: Day 3 of 4, session 3 of 4

#### [day3#audit-is-one-day] The audit was one day; the model decides every day

*After the audit*

- **Inputs change.** A new upload form, a new income source, a rule change.
- **Applicants change.** A new programme brings households the model rarely saw.
- **Use changes.** A queue order slowly becomes a decision nobody checks.

> An audit finding holds until something changes. A schedule of output reviews finds out when.

#### [day3#review-schedule] Every review has a date, a source and an owner

*The schedule the fund agreed*

| Review | How often | Read from | Owner |
| --- | --- | --- | --- |
| Selection rate and missing-income share by group | monthly | every scored application | the fund's data scientist |
| FNR by group | quarterly | an audit sample: applications drawn by lot and reviewed in full | the internal auditor |
| A trigger fired: a rule, agreed in advance, that starts an investigation | within two weeks | the review above | the modelling lead; the director decides |

#### [day3#noise-in-small-groups] How much does a month's selection rate swing?

*Six months in which nothing changed*

- **49% to 55%** Saudi women, about 750 a month
- **36% to 59%** non-Saudi women, about 110 a month

> In a small group, the rate swings this much by chance alone.

#### [day3#two-trigger-rules] Which rule would you run for the fund?

*Two trigger rules on one year*

| Rule | Fired | False alarms | First true alarm |
| --- | --- | --- | --- |
| A: one month more than 5 points below the baseline (its first six months) | 10 | 5 | February 2026 |
| B: two months pooled, interval below the baseline's | 4 | 0 | March 2026 |

> **Rule B.** It is a month slower and never fires at noise. A trigger that fires at noise is soon ignored, and then it misses the real change.

#### [day3#inputs-beside-outputs] The same year, read from the inputs

*Non-Saudi women with no recorded income, by month*

| Item | Value |
| --- | --- |
| Jul to Jan, highest month | 33% |
| February 2026 | 51% |
| March to June, lowest month | 59% |

The inputs showed the cause in the first month. Inputs explain; outputs confirm.

A recorded value can mislead too: the form records the self-employed's gross income, which overstates what they earn.

#### [day3#audit-sample-by-group] An audit sample drawn by lot shows who was wrongly declined

*Only reviewed cases measure misses*

| Non-Saudi women, audit sample | Eligible | FNR | 95% interval |
| --- | --- | --- | --- |
| Q1 (Jul to Sep 2025) | 100 | 22.0% | 15.0 to 31.1 |
| Q2 | 101 | 23.8% | 16.5 to 32.9 |
| Q3 | 85 | 35.3% | 26.0 to 45.9 |
| Q4 (Apr to Jun 2026) | 96 | 52.1% | 42.2 to 61.8 |

50 per group a month gives about ±10 points a quarter; ±5 needs about 190 a month.

#### [day3#user-training] One page tells the officers what the score can and cannot do

*Training the people who use the score*

| The note covers | For the screening model |
| --- | --- |
| What it is for | to order the officer's queue; an officer must decide every application |
| Where it is weaker | it misses eligible non-Saudi women more often; worse when income is missing |
| When not to rely on it | when income is missing, for household types it rarely saw, after a form or rule change |
| What to report | any case the officer thinks it got wrong |

#### [day3#check-trigger] A small group's rate drops one month

*Checkpoint*

**Question:** This month non-Saudi men's selection rate is 9 points below their baseline, from 87 applications. The two-month interval rule has not fired, and their missing-income share is flat. What do you do?

- A. Suspend the model for non-Saudi men until the cause is found
- B. Lower their threshold to restore the baseline rate
- C. Record it and keep the schedule; look again next month
- D. Stop the monthly review for groups this small

#### [day3#lab-3-3] A year of output reviews

Lab 3.3 · 25 min

Run a year of monthly output reviews on the screening model's deployment records, find the month a trigger fires, read the audit sample and write the training note.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_3_output_reviews.ipynb)

- [ ] Read the deployment records and the review schedule (3 min)
- [ ] Monthly selection rates by group with intervals (6 min)
- [ ] Apply two trigger rules and find when each fires (6 min)
- [ ] Error rates by group from the audit sample, by quarter (5 min)
- [ ] Size the audit sample and write the training note (5 min)
- [ ] ✱ Stretch: Find the smallest monthly audit sample that still detects the change within one quarter

### Session 4: Mitigation and its cost

#### [day3#s4] Mitigation and its cost

*Session 4*

- Apply reweighting before training
- Apply group thresholds after training
- Compare accuracy and disparity, and recommend

Course map: Day 3 of 4, session 4 of 4

#### [day3#three-points] You can act before training, during it, or after it

*Narrowing a measured gap*

- **Before: pre-processing.** Change the training data: weigh rows, resample, relabel, fix a feature.
- **During: in-processing.** A constraint in the fitting, such as Fairlearn's reductions. Not practised here.
- **After: post-processing.** Change the decision rule: **a threshold per group**.

Any of these is a mitigation: a change made to narrow a gap, with a cost of its own.

#### [day3#reweighting] Reweighting gives under-represented combinations of group and label more weight

*Before training*

```python
# file: python
pg  = df["group"].value_counts(normalize=True)
py  = df["y"].value_counts(normalize=True)
pgy = df.groupby(["group", "y"]).size() / len(df)
idx = pd.MultiIndex.from_arrays([df["group"], df["y"]])
w   = (pg[df["group"]].to_numpy() * py[df["y"]].to_numpy()
       / pgy.reindex(idx).to_numpy())
model.fit(X, y, logisticregression__sample_weight=w)
```

- Declined women and approved men weigh more (approved non-Saudi men 1.09, approved non-Saudi women 0.92); the weights average 1
- With the weights, group and label are independent in the training data
- It can only fix what the **labels' balance** causes

#### [day3#group-thresholds] A threshold per group, tuned on one half and reported on the other

*After training*

- Target: each group's FNR equal to the tuning half's overall 22.5%
- Non-Saudi women 0.468, non-Saudi men 0.470, Saudi men 0.499, Saudi women 0.511
- Reported on reviewed applications not used to tune

- **A legal question, not only a technical one.** The rule now uses gender and nationality at the moment of decision. The data protection officer and legal counsel decide whether that is allowed and how it is explained.

#### [day3#mitigation-results] How far does each mitigation narrow the gap?

*Reported on 6,050 reviewed applications*

|  | Accuracy | Largest FNR gap | FNR, non-Saudi women |
| --- | --- | --- | --- |
| Baseline | 84.5% | 12.9 pts | 34.9% |
| Reweighting | 84.5% | 12.6 pts | 34.9% |
| Group thresholds | 84.5% | 10.0 pts | 32.2% |

> **Accuracy did not fall.** The cost here is not accuracy: it is a rule that uses gender and nationality, and a gap that remains.

#### [day3#check-mitigation] Which mitigation would you recommend?

*Checkpoint*

**Question:** Reweighting moved the FNR gap from 12.9 to 12.6 points. Group thresholds moved it to 10.0, at the same accuracy. The gap comes mostly from missing and mis-recorded income. What do you recommend to the director?

- A. Group thresholds as the permanent fix, since accuracy did not fall
- B. Fix income recording first; thresholds only as an approved interim measure
- C. Reweighting, because pre-processing is always preferable
- D. Neither, since the gap is not closed completely

#### [day3#recommendation] Fix the source, use thresholds only as an interim, and say what remains

*The audit's recommendation*

1. **1 · Source** verify or impute income properly; net income for the self-employed
2. **2 · Interim** group thresholds, if legally approved, with officer review of declines
3. **3 · Monitor** scheduled output reviews by group, with an audit sample drawn by lot

#### [day3#lab-3-4] Reweighting and a threshold change

Lab 3.4 · 25 min

Apply reweighting and a threshold change and compare accuracy and disparity.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D3_4_apply_reweighting_threshold.ipynb)

- [ ] The baseline: accuracy and gaps (4 min)
- [ ] Reweight the training data and retrain (8 min)
- [ ] Group thresholds on the baseline model (7 min)
- [ ] One comparison table and a recommendation (6 min)
- [ ] ✱ Stretch: Repeat the threshold change for the intersection of Day 3 Session 1

#### [day3#wrap-up] Measure by group, choose the criterion by the harm, keep checking after release

*Day 3 · Three things to keep*

- **Measure.** Four metrics by group and intersection; non-Saudi women are missed at 30%. A gap gets its own interval.
- **Choose.** Different base rates make criteria conflict. For support by need: equal false negative rates.
- **Keep checking.** Triggers with intervals, inputs beside outputs, an audit sample by lot, and officers told the limits.

#### [day3#next] Document and assess

*Tomorrow · Day 4*

- A description of the de-identified release, filled from its log
- What the screening model is for, and its performance by group
- Four risks scored from measured evidence on the national framework's scales
- A peer's fairness claim rerun, and the choices that changed it
