---
course: "Responsible Data Science: Privacy, Fairness and Documentation"
code: "DS-309"
version: "2027.5.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-309/slides/day2.html"
---

# Responsible Data Science: Privacy, Fairness and Documentation

## Day 2: Release with less risk

Generalisation, differential privacy, differencing attacks, masked test data and output filters

#### [day2#title] Release with less risk

*SDAIA Academy · Responsible Data Science: Privacy, Fairness and Documentation*

Day 2: Generalisation, differential privacy, differencing attacks, masked test data and output filters

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-309

#### [day2#agenda] Release with less risk

*Today*

- **Session 1 · Generalisation and suppression**: Generalise and suppress until every record hides among five, and measure what the analysis loses
- **Session 2 · Differential privacy for counts**: The promise of differential privacy, calibrated noise on counts, and the error a budget costs
- **Session 3 · Differencing attacks on minimum-group rules**: Two allowed answers that differ by one person beat a minimum-group rule; an overlap audit and noise each stop part of it
- **Session 4 · Format-preserving masking and output filters**: A test copy that keeps formats, check digits and joins, and a filter that checks outputs before they leave

#### [day2#review-day1] What did the linkage attack actually need?

*Review of Day 1*

**Question:** Yesterday three fields linked 99.2% of the register's applicants to their income and decision. The data protection officer asks what the attacker had to have. Which answer is right?

- A. The key that maps study codes back to applicants
- B. At least one direct identifier left in the release
- C. An outside file sharing birth date, gender and postcode with the release
- D. The applicants' incomes, to match them to the release

### Session 1: Generalisation and suppression

#### [day2#s1] Generalisation and suppression

*Session 1*

- Generalise quasi-identifiers along a hierarchy
- Suppress the records that stay below k
- Measure the utility cost on key statistics

Course map: Day 2 of 4, session 1 of 4

#### [day2#hierarchies] A birth date and a postcode can be told at several levels of detail

*Saying less without saying nothing*

| Level | birth | place |
| --- | --- | --- |
| 0 | birth date 1989-10-20 | postcode 10900 |
| 1 | birth year 1989 | district DL-07 |
| 2 | five-year band 1985-1989 | region R12 |
| 3 | ten-year band 1980-1989 |  |

Replacing a value with a more general one is generalisation; the ladder is the field's hierarchy. Every level up merges classes.

#### [day2#lattice-search] Which combination keeps the most detail with at most 1% exposed?

*Records in classes below five on birth, gender, nationality and place*

| Of 60,000 records | postcode | district | region |
| --- | --- | --- | --- |
| birth date | 60,000 | 60,000 | 59,870 |
| birth year | 41,404 | 8,576 | 1,744 |
| five-year band | 13,488 | 1,728 | 293 |
| ten-year band | 7,669 | 738 | 84 |

- **Five-year band and region**: 293 records below five
- Ten-year band and district misses narrowly: 738 is 1.2%
- Each combination is a node of a lattice; tools search it for the least general node that meets the target

#### [day2#suppression] Suppress the records still below five, and log how many

*The last step*

- **59,707** records kept
- **293** suppressed (0.49%)
- **k = 5** every record hides among five

> **They are not random.** They are the rare combinations: mostly non-Saudi applicants in small regions. The cost of the control lands on the smallest groups.

#### [day2#utility-cost] How far did the researcher's figures move?

*What the analysis lost*

| Statistic | Before | After | Change |
| --- | --- | --- | --- |
| Approval rate, women | 0.5056 | 0.5054 | -0.04% |
| Approval rate, men | 0.4266 | 0.4265 | -0.02% |
| Mean income, Region R10 | 8,211 | 8,128 | -1.01% |
| Mean income, Region R12 | 8,313 | 8,313 | 0.00% |
| Mean household size, non-Saudi | 4.526 | 4.517 | -0.20% |

What the data can still answer after treatment is its utility: here nothing moved by more than about 1%.

#### [day2#linkage-after] The same register now meets the treated release

*The attack, rerun*

**99.2% → 0** register applicants linked to exactly one record, before and after treatment

- **Identity disclosure.** Blocked for this outside file: every match now has at least five candidates.
- **Attribute disclosure.** Not blocked: if all five candidates are on social security, the attacker learns that about the neighbour.

#### [day2#k-limits] k protects the fields you chose against the attacks you imagined

*When k-anonymity is not enough*

- **Homogeneity.** Everyone in the class shares the sensitive value.
- **Background knowledge.** The attacker knows a field you did not treat as a quasi-identifier.
- **Repeated releases.** Two treated versions of the same table, intersected, shrink the classes.

> **Takeaway.** Treat row-level releases as personal data under an agreement, even at k of five. For published numbers, use a control whose guarantee does not rest on the fields you chose.

#### [day2#check-suppress] Suppress more, or generalise more?

*Checkpoint*

**Question:** At five-year band and district, 1,728 records (2.9%) are below five. The researcher wants to keep the district. The data scientist can suppress those 1,728 or move to region and suppress 293. What should she weigh?

- A. Which small groups the 1,728 are, and whether the researcher's question needs the district
- B. Always the option with fewer suppressed records
- C. Always suppression, since it leaves every kept record exact
- D. Whichever option gives the higher k

#### [day2#lab-2-1] Reach k of five

Lab 2.1 · 25 min

Reach k of at least five and measure the change in three key statistics.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_1_reach_k_least.ipynb)

- [ ] Three key statistics before treatment (5 min)
- [ ] Generalise birth date and postcode step by step (8 min)
- [ ] Suppress what is still below five (4 min)
- [ ] The three statistics after treatment (5 min)
- [ ] Rerun the linkage (3 min)
- [ ] ✱ Stretch: Find a second treatment that keeps the district, and compare its cost

### Session 2: Differential privacy for counts

#### [day2#s2] Differential privacy for counts

*Session 2*

- State what the differential privacy promise covers and what it does not
- Add calibrated noise to counts with a library
- Measure the error that a budget costs

Course map: Day 2 of 4, session 2 of 4

#### [day2#dp-promise] What can a publisher promise each applicant?

*Differential privacy*

- Compare two datasets that differ by **one applicant**
- A randomised release gives almost the same **distribution of outputs** on both
- **Epsilon** bounds "almost": smaller epsilon, closer distributions, more privacy
- It holds whatever the attacker knows, including every other record

- **What it does not promise.** That nothing about the population is learnt. A count shows that a district has many approvals; that is the point of publishing it.

#### [day2#sensitivity] How much noise hides one applicant in a district count?

*Calibrating the noise*

1. **1 · Sensitivity** the most one person can change the answer: 1 for a district count
2. **2 · Scale** sensitivity divided by epsilon
3. **3 · Noise** drawn from a Laplace distribution with that scale: mostly small, rarely large

- **epsilon 1.** scale 1: typical error about one applicant
- **epsilon 0.5.** scale 2
- **epsilon 0.1.** scale 10: typical error about ten

#### [day2#opendp-code] The library builds the measurement and tells you what it spends

*A library does the arithmetic*

```python
# file: python
import opendp.prelude as dp
dp.enable_features("contrib")
domain = dp.vector_domain(dp.atom_domain(T=int), size=59)
meas = dp.m.make_laplace(domain, dp.l1_distance(T=int), scale=1 / eps)
released = meas(counts)          # 59 noisy counts
meas.map(d_in=1)                 # the epsilon spent when one person changes
```

> **Epsilon is the release's privacy budget.** `map` computes what was spent. Never trust an epsilon typed in a report.

#### [day2#error-by-budget] How wrong is a small district's count at each epsilon?

*300 repeated releases per setting*

| epsilon | Mean absolute error | 95% of errors within | Relative error, ten smallest districts |
| --- | --- | --- | --- |
| 0.1 | 9.98 | 30 | 16.0% |
| 0.5 | 1.92 | 6 | 3.1% |
| 1.0 | 0.85 | 3 | 1.5% |

59 districts, 27,189 approved applicants, smallest district 36.

Ten times less budget costs about ten times more error.

#### [day2#recommend-budget] Which epsilon would you recommend to the director?

*From errors to a decision*

- The use: a dashboard that compares districts
- The rule agreed with the director: typical error under **5%** in the smallest districts
- 0.1 fails (16%); 0.5 meets it (3.1%); 1.0 meets it with margin
- **Epsilon 0.5 per release**: the smallest of the three tested that meets the rule

- **The budget is per release.** Each refresh of the dashboard spends it again.

#### [day2#post-processing] A noisy count comes out below zero. May you change it?

*Publishing a noisy count*

- **Clamp.** Yes: negative counts set to zero.
- **Round.** Whole numbers for a dashboard.
- **Aggregate.** Regional totals summed from district counts.

> **Post-processing.** Anything computed from a released value spends no more budget.

> **What goes wrong.** Recomputing from the true data "to fix" a strange value spends budget, usually without anyone noticing.

#### [day2#check-epsilon] What does a smaller epsilon buy?

*Checkpoint*

**Question:** The data scientist releases the 59 district counts at epsilon 0.1 instead of 0.5. The director asks what changed. Which statement is right?

- A. The large districts now carry most of the error
- B. The counts are now private, where before they were not
- C. The noise is 59 times larger, one share per district
- D. Each count's noise is about five times larger, and the guarantee is stronger

#### [day2#lab-2-2] District counts at three budgets

Lab 2.2 · 25 min

Release district counts at three budgets and plot the error.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_2_release_district_counts.ipynb)

- [ ] True counts of approved applicants by district (4 min)
- [ ] One noisy release with the library (6 min)
- [ ] Repeat at three budgets (7 min)
- [ ] Plot the error against the budget (5 min)
- [ ] Recommend a budget (3 min)
- [ ] ✱ Stretch: Post-process the counts (no negatives, whole numbers) and check that the error does not grow

### Session 3: Differencing attacks on minimum-group rules

#### [day2#s3] Differencing attacks on minimum-group rules

*Session 3*

- Recover one person's value from two answers that each pass a minimum-group rule
- Audit a new query or release against every earlier one for differences below the threshold
- Compare fixed tables, rounding and noise as defences by what each stops and what it costs

Course map: Day 2 of 4, session 3 of 4

#### [day2#query-service] Ask about any group of ten or more, and the service answers

*A statistics service with a minimum-group rule*

```python
# file: the fund's statistics service
ask(district == "DG-05")
# 247 applicants, 109 approved
ask(district == "DG-05", women, non-Saudi, born before 1966)
# refused: fewer than 10 applicants
```

> **The rule checks each answer alone.** No answer is about fewer than ten people. That is all it guarantees.

#### [day2#small-cell-recall] Small-cell rules protect one table; an attacker combines several answers

*One table, or many answers*

> **Recap.** A small-cell rule suppresses counts below a minimum. Complementary suppression then hides a few more, so that totals cannot give them back.

> **New today.** Answers that each pass the rule, and differ from each other by one person.

#### [day2#pair-differs-by-one] He is the only man in DH-06 born on that day. Was he approved?

*One neighbour, two allowed queries*

| Query | Applicants | Approved |
| --- | --- | --- |
| District DH-06 | 1,344 | 612 |
| District DH-06, without men born on 10 July 1966 | 1,343 | 612 |
| Difference: the neighbour | 1 | 0: declined |

- Subtracting two allowed answers is a differencing attack
- Needed: the neighbour's district, gender and birth date, and that he applied
- On the fund's service it recovers **20 of 20** decisions; no query is refused

#### [day2#differencing] Two refreshes of the dashboard, eight days apart

*Two ordinary publications*

The smallest approved cell in either refresh is 36: "suppress below 5" removes nothing.

| District DG-05 | Refresh of 21 June | Refresh of 29 June | Difference |
| --- | --- | --- | --- |
| Applications | 246 | 247 | 1 |
| Approved | 108 | 109 | 1 |

- A neighbour knows one family in DG-05 applied in those days. The pair tells her it was **approved**
- The risk is in the difference, which nobody published and nobody checked

#### [day2#tracker] Add the first two answers and subtract the third. What is left?

*Padding the query*

- approved(target **or** all men) + approved(target **or** no men) − approved(everyone) = approved(target)

- Each of the three queries covers more than 20,000 applicants, and no two of them differ by fewer
- Such a padded set of queries is a tracker. Almost any database with a minimum-group rule has one (Denning, Denning and Schwartz, 1979)

#### [day2#overlap-audit] An overlap audit checks each new query against every answer already given

*Defence 1 · the overlap audit*

- Refuse a query whose difference from any earlier answer is 1 to 9 people
- Stops all 20 pair attacks: the second query is refused
- Refuses **12 of 177** honest queries: a district's total after its Saudi count, where its non-Saudi group is small

- **What it cannot see.** The tracker: no pair is close. Answers given to other users, or released elsewhere, unless the audit holds them all.

#### [day2#noise-against-differencing] With noise, how often is the attacker right?

*Defence 2 · noise on every answer*

- **100%** attacker right on exact answers (20 of 20)
- **56.4%** right when each answer carries noise at epsilon 0.5 (4,000 guesses): close to a coin toss

> **Same question, same answer.** Otherwise the attacker asks a hundred times and averages the noise away.

#### [day2#differencing-defence] Each defence stops part of the attack and costs something

*Choosing a defence*

| Defence | Stops | Costs |
| --- | --- | --- |
| Fixed tables | new cuts on request | an audit of each new table against everything published |
| Rounding to 5 | most differences of one | some differences still cross a boundary and show exactly |
| Overlap audit | pairs of close queries | refused honest queries; trackers pass; every answer kept |
| Noise | pairs and trackers alike | a few applicants of error in every answer |

> **The choice.** A fixed set of tables: exact counts, audited against everything already out. Free queries or frequent refreshes: noise.

#### [day2#check-differencing] What stops the pair attack?

*Checkpoint*

**Question:** The service answers any group of 10 or more. Two allowed queries, 1,344 and 1,343 applicants, reveal one applicant's decision. Planners ask free queries every day. What protects applicants without refusing honest queries?

- A. Raise the minimum group from 10 to 50
- B. Add noise to every answer and repeat it for repeated queries
- C. Suppress complementary cells in every answer
- D. Audit each query against every earlier answer

#### [day2#lab-2-3] Attack the minimum-group rule

Lab 2.3 · 25 min

Recover applicants' decisions from the fund's statistics service through pairs of allowed queries, then add an overlap audit and noise and attack again.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_3_differencing_attack.ipynb)

- [ ] Query the service and read its minimum-group rule (3 min)
- [ ] Recover one applicant's decision with a pair of queries (6 min)
- [ ] Run the attack on twenty targets and count the successes (5 min)
- [ ] Add an audit that refuses overlapping queries, and attack again (6 min)
- [ ] Answer with noise and measure the attacker's accuracy (5 min)
- [ ] ✱ Stretch: Pad the target with a large group (a tracker) and see whether the overlap audit still catches it

### Session 4: Format-preserving masking and output filters

#### [day2#s4] Format-preserving masking and output filters

*Session 4*

- Mask identifiers with a keyed, deterministic replacement that keeps format, check digit and joins
- Verify a masked copy: validators pass, joins hold, no original value remains
- Measure an output filter's recall and precision on seeded outputs, and choose to block or redact

Course map: Day 2 of 4, session 4 of 4

#### [day2#test-copy-request] A test copy must pass the format checks and keep the joins, with no real identifier

*The developers' request*

- **Random strings.** Fail the format checks and break every join to payments.
- **A keyed hash.** A fixed code made with a secret key. Keeps joins, loses the format, and two values can end up the same.
- **Format-preserving masking.** Keeps format, check digit and joins; reversible only with the key.

#### [day2#fpe-how] A secret key turns each number into another of the same format

*One applicant, three identifiers*

| Identifier | Real | Masked |
| --- | --- | --- |
| Applicant number | `YH-016392` | `YH-910767` |
| Case reference | `YC-2024-016392-1` | `YC-2024-910767-1`, check digit recomputed |
| National identifier | `SYN6370897` | `SYN3974597` |

- Same input, same output, never two alike: the joins survive
- The key stays with the data protection officer, never in the test system

#### [day2#reserved-range] How many masked numbers belong to some other real applicant?

*60,000 masked values of each kind*

- **0** applicant numbers: real ones start with 0, masked ones with 9
- **324** national identifiers: real and masked values share one range

> Move masked values into a test range no real record uses wherever the format allows, and check for look-alikes where it does not.

#### [day2#verify-masked-copy] Three tests a masked copy must pass

*Verify before handing over*

| Test | Result |
| --- | --- |
| The case system's format checks pass | 100% of three identifiers |
| Joins hold | 8,000 of 8,000 payments join their applicant |
| No original value remains | 0 real applicant numbers; notes dropped |

> **Still personal data.** The key reverses it, and 59,458 of 60,000 records stay unique on birth date, gender and postcode.

#### [day2#output-filter] An output filter scans every report, export, label and drafted reply

*The last check before anything leaves*

1. **Draft** a report, an export, a label, a reply
2. **Filter** yesterday's detection rules, a name list, small cells
3. **Decide** pass, redact (remove the identifier) or block

> It catches what the release controls did not: an analyst's slip, a free-text field, a draft written with an assistant.

#### [day2#filter-measured] Seeded outputs show what the filter misses before real ones do

*Measure the filter like a detector*

300 drafts: 138 seeded with personal data, 49 with look-alikes such as payment batches and office codes.

| Filter | Recall | Precision | Missed |
| --- | --- | --- | --- |
| Official formats only | 92% | 100% | 8 mobiles with spaces, 3 numbers without a hyphen |
| Tolerant of typed variants | 100% | 100% | none |

#### [day2#block-or-redact] Block the output, or redact it and let it go?

*The filter found an identifier*

| Output | Action | Because |
| --- | --- | --- |
| Export row | block | the rest of the row still describes the person |
| Report | block | a person in a report means the analysis went wrong |
| Label | redact | the count stays useful without the identifier |
| Reply | redact | the reference is the only personal part |

Redact only when the identifier is the only personal part.

#### [day2#check-masking] Is the masked test copy anonymised?

*Checkpoint*

**Question:** The masked copy passes every format check, keeps all 8,000 payment joins and holds no real applicant number. The project manager wants to call it anonymised and give a contractor access. What do you answer?

- A. Yes: no real identifier remains in it
- B. Yes, once the masking key is deleted
- C. No: the check digits must fail validation first
- D. No: the key reverses it, and other fields still single people out

#### [day2#lab-2-4] A masked test copy and an output filter

Lab 2.4 · 25 min

Mask the applicant table for the developers' test system, verify it, then measure an output filter on 300 seeded draft outputs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D2_4_masking_and_filters.ipynb)

- [ ] Read the developers' request and the validators (3 min)
- [ ] Write keyed, format-preserving replacements for three identifiers (7 min)
- [ ] Mask the table and run the validators and the join test (5 min)
- [ ] Run the output filter on the seeded outputs and measure it (6 min)
- [ ] Choose block or redact for each kind of output (4 min)
- [ ] ✱ Stretch: Find the rare records that stay recognisable after masking and decide what else the test copy needs

#### [day2#wrap-up] Every control has a guarantee, a cost and a test

*Day 2 · Three things to keep*

- **k-anonymity.** k of five on the chosen fields; 293 records suppressed, mostly from small groups; no guarantee beyond those fields.
- **Differential privacy.** A guarantee whatever the attacker knows; error near one over epsilon; the defence that stops differencing.
- **Masking and filters.** A masked copy keeps formats and joins and stays personal data; a filter is trusted once its recall is measured.

#### [day2#next] Audit for fairness

*Tomorrow · Day 3*

- Error rates of the screening model by gender, region and nationality, and for two attributes at once
- Two meanings of "fair" that cannot both hold, and how to choose
- Two fixes and their cost, then a year of checks after release
- Before tomorrow: make sure you can compute an error rate and its interval
