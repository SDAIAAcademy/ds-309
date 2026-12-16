---
course: "Responsible Data Science: Privacy, Fairness and Documentation"
code: "DS-309"
version: "2027.3.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-309/"
---

# Responsible Data Science: Privacy, Fairness and Documentation

Find the personal data, including the fund's own formats, measure and reduce re-identification risk, release counts that resist differencing, mask test data and filter outputs, audit a screening model with fairness metrics, keep the audit running after release, and document a release so that someone else can rerun it

Participants take the synthetic applicant data and eligibility-screening model of a fictional public housing support fund through the checks a release needs: they detect personal data in fields and free text, including the fund's own identifier formats, choose release controls by guarantee and cost, measure re-identification risk and de-identify the table, publish differentially private counts, attack a minimum-group rule by differencing and defend it, mask a test copy that keeps formats and joins, and measure an output filter. They audit the model with fairness metrics by group and intersection, choose a criterion by the harm of each error, weigh two mitigations, set the scheduled output reviews and user training that keep the audit running, and write the datasheet, the intended-use and per-group performance statement, evidence-based risk scores and a rerun of a fairness claim. Synthetic data and multi-release privacy budgets are DS-405; calibration and explanation are DS-305.

- **Audience:** Practitioners. Data scientists and analysts who have completed the level 200 set or can show equivalent work: an analysis they framed, carried out and explained to a stakeholder.
- **Prerequisites:** AE-201 Machine Learning Foundations and Model Evaluation; DS-207 Responsible Data Practice in Analytical Work; Trains and evaluates a classifier in Python; Computes error rates and confidence intervals for proportions; Setup: a laptop CPU with uv, or Google Colab. No lab calls or downloads a model. See labs/README.md.
- **Case study:** A public housing support fund: A fictional public housing support fund (the case organisation) screens applications for housing support with an eligibility screening model. A researcher asks for an extract, the fund wants to publish district counts and run a statistics service, developers want a test copy of the applicant table, and internal audit wants the model audited and monitored: participants take 60,000 synthetic applicant records, a linkable public register, 12,000 scored and reviewed applications and a year of deployment records through every check a release needs. All data is synthetic, generated with a fixed seed, and planted with the problems the labs find.

## Outcomes

- LO1 (Applied): Find the personal data in a table and its free text, including the fund's own identifier formats, and choose a release control by its guarantee and cost, given the applicant table and five described releases
- LO2 (Applied): Measure re-identification risk from quasi-identifiers and reduce it while tracking analytic utility, given 60,000 synthetic applicant records and a linkable external file
- LO3 (Applied): Compute differentially private counts and test a release rule against differencing attacks, stating what each defence costs in accuracy, given three candidate budgets and the fund's minimum-group query service
- LO4 (Applied): Prepare a masked test copy that keeps formats, check digits and joins, and measure an output filter's recall and precision before outputs leave the fund, given the applicant table and seeded draft outputs
- LO5 (Performance): Audit a screening model with fairness metrics by group and intersection, choose the criterion that fits the decision, evaluate two mitigations and set the scheduled output reviews that keep the audit running, given a scored test set and a year of deployment records
- LO6 (Performance): Build the datasheet, the intended-use and per-group performance statement and the evidence-based risk scores a reviewer needs, and rerun a fairness claim to test its evidence, given the participant's capstone release

## Day 1: Find the personal data

Identifiers and the fund's own formats, release controls, linkage and disclosure risk

#### [day1#title] Find the personal data

*SDAIA Academy · Responsible Data Science: Privacy, Fairness and Documentation*

Day 1: Identifiers and the fund's own formats, release controls, linkage and disclosure risk

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-309

#### [day1#four-days-one-release] Four days take one release through every check it needs

*The course at a glance*

- **Day 1 · Find.** Identifiers and the fund's own formats, release controls, linkage, measured risk.
- **Day 2 · Reduce.** Generalisation, differential privacy, differencing attacks, masking and output filters.
- **Day 3 · Audit.** Fairness metrics, criteria that conflict, two mitigations, reviews after release.
- **Day 4 · Document.** Datasheet, intended use by group, risk scores from evidence, a claim rerun.

> **Day 5 · Capstone.** A release pack for a second case, a scholarship allocation model, in a public repository, reviewed for ten minutes with one disparity recomputed live.

#### [day1#how-this-course-works] Every claim about risk or fairness ends in a measured number

*How this course works*

- **Measure, then decide.** Unique records, linkage success, error against budget, error rates with intervals. A control without a measurement is a hope.
- **Reference states.** Every lab starts from supplied files. Nothing depends on an earlier lab, and every exercise has a safety net.
- **Synthetic data only.** 60,000 invented applicants. Identifiers carry the marker `SYN`. No lab calls or downloads a model.

> **AI policy.** AI off for the supervised check and for Lab 1.1. In the other labs an assistant may explain a method or an error, but it does not produce the audit. In the capstone anything goes, and you defend it live.

#### [day1#the-case] A housing support fund and its screening model

*One case all week*

A fictional public fund that screens applications for housing support (the case organisation). Its **eligibility screening model** (نموذج فرز الاستحقاق) scores each application before an officer decides.

- **A researcher's request.** A university researcher asks for row-level data on household size, income and approval.
- **Publications and a test copy.** District counts for a public dashboard, and a masked copy for the developers of a new case system.
- **An audit.** Internal audit asks whether the model misses eligible applicants more often in some groups, and how to keep checking.

#### [day1#setup-check] Open the labs in Colab, or run them locally with uv

*Lab environment*

1. **Colab:** open a notebook from the course page. Its first cell clones the repository and installs two libraries.
2. **Locally:** the commands on the right. A laptop processor is enough; the slowest lab runs in about a minute.
3. Exercises raise an error until you fill them in. The cell after each one supplies a reference result, so the rest of the notebook still runs.

```bash
# file: terminal (local option)
git clone https://github.com/SDAIAAcademy/ds-309
cd ds-309/labs
uv sync
uv run jupyter lab
```

#### [day1#agenda] Find the personal data

*Today*

- **Session 1 · Finding personal data, including the fund's own formats**: Direct identifiers, quasi-identifiers and sensitive attributes, and detection rules for the identifier formats only the fund uses, measured for recall and precision
- **Session 2 · Release controls: guarantee and cost**: Five release controls compared by what each guarantees, what it costs the analysis and what it needs around it; the classification level is recalled, not taught
- **Session 3 · Linkage attacks**: How a release with no names is joined to an outside file, and what a link discloses
- **Session 4 · Measuring disclosure risk**: Equivalence classes, uniqueness and k, and why k alone misses what a group reveals

### Session 1: Finding personal data, including the fund's own formats

#### [day1#s1] Finding personal data, including the fund's own formats

*Session 1*

- Tell direct identifiers, quasi-identifiers and sensitive attributes apart in a real table
- Write detection rules for the fund's own identifier formats in fields and free text
- Measure a detector's recall and precision on a labelled sample before trusting it

Course map: Day 1 of 4, session 1 of 4

#### [day1#pdpl-recap] The law decides what may leave; this course measures what still identifies

*Recap from DS-207*

- **Purpose.** Data collected to decide support is used for that; another purpose only in the cases the law lists (PDPL Art. 10).
- **Minimum necessary.** Each field that leaves has a reason tied to the purpose.
- **Still personal.** DS-207: a pseudonymised extract is still personal data.

#### [day1#three-kinds-of-field] Direct identifiers, quasi-identifiers and sensitive attributes

*Not every field identifies the same way*

| Kind | What it does | In the fund's table |
| --- | --- | --- |
| **Direct identifier** | Points at one person by itself | national identifier, name, mobile, e-mail, the fund's applicant number |
| **Quasi-identifier** | Points at one person in combination, and someone outside could know it | birth date, gender, postcode, district, nationality, household size |
| **Sensitive attribute** | What an attacker wants to learn | income, social security, disability in the household, the fund's decision |
| **Free text** | Can hold any of the above | the officers' case notes |

#### [day1#quasi-test] Ask who outside the fund could already know the value

*How to tell a quasi-identifier*

- A **neighbour** knows the postcode and roughly the household size
- An **employer** knows the sector and the birth date
- A **public list** may hold name, birth date, gender and postcode together
- If an outsider can know it, an outsider can **join on it**

- **Three ordinary fields.** In 1990 United States census data, 87% of people were likely unique on five-digit ZIP code, gender and date of birth.

#### [day1#notes-hold-identifiers] Case notes hold identifiers that no column was meant to

*The field everyone forgets*

Prompt for case_note:

```text
Called back on 05-SYN-418203 about the lease.
```

Prompt for case_note:

```text
Spoke to Fulana at the branch; brother handles the file.
```

Prompt for case_note:

```text
Duplicate file found under SYN5520147.
```

**2,470** of 60,000 notes hold a mobile, a national identifier or a first name (Lab 1.1)

> **What goes wrong.** A pipeline drops the identifier columns and keeps the note "for context". The extract now carries names and numbers in free text.

#### [day1#fund-formats] No off-the-shelf detector knows the fund's own numbers

*Formats only the fund knows*

| Format | Example | Personal data? |
| --- | --- | --- |
| **Applicant number** | `YH-029234`, also typed `YH029234` | yes: it opens one person's file |
| **Case reference** | `YC-2025-057777-0`, last digit a check digit | yes: one person's case |
| Payment batch | `YC-2024-688386` | no: one number for hundreds of applicants |
| Voucher | `YC-2024-123456-7` | no, though it has the shape of a case reference |
| Form code | `YH-F12` | no: a form, not a person |

> **Start from the fund's own register of formats**, not from a library's defaults.

#### [day1#rule-shape-and-check] Shape, validation and context, each one measured

*A detection rule has three parts*

- **Shape.** A pattern, `\bYH-?\d{6}\b`, that tolerates the variants officers type.
- **Validation.** A test the value must pass, such as the case reference's check digit.
- **Context.** Words nearby that raise confidence: "case", "file", "appeal".

> **Each part trades recall against precision.** A check digit removes look-alikes and also drops the references an officer mistyped.

#### [day1#measure-a-detector] 1,500 notes labelled by an officer decide which rule to use

*Measure before you trust*

| Rule | Recall | Precision |
| --- | --- | --- |
| Applicant number, hyphen required | 77.7% | 100% |
| Applicant number, hyphen optional | 100% | 100% |
| Case reference, shape only | 100% | 71.5% |
| Case reference, shape and check digit | 94.5% | 95.1% |

Recall: notes found ÷ notes that hold it. Precision: right hits ÷ all hits.

#### [day1#check-detector] Which case-reference rule do you run before notes leave?

*Checkpoint*

**Question:** Of 309 labelled case references, rule A finds all 309 and flags 432 notes; rule B finds 292 and flags 307. The notes go to an outside researcher. Which rule do you run?

- A. B: 95% precision means fewer notes are redacted for nothing
- B. B: a valid check digit proves the number is a case reference
- C. A, with a person reading the notes that only its shape matched
- D. Either: each is above 90% on one of the two measures

#### [day1#lab-1-1] Tag the fields and detect the fund's formats (AI-off)

Lab 1.1 · 25 min

Tag each applicant field by identifiability, then write and measure detection rules for the fund's own identifier formats in case notes (AI-off).

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_1_tag_each_applicant.ipynb)

- [ ] Load the table and list its fields (3 min)
- [ ] Tag each field by identifiability (6 min)
- [ ] Find generic identifiers in the case notes (4 min)
- [ ] Write detection rules for the fund's own formats (7 min)
- [ ] Measure recall and precision on the labelled sample (5 min)
- [ ] ✱ Stretch: Send shape-only matches to a person instead of dropping them, and count the notes a person would read

### Session 2: Release controls: guarantee and cost

#### [day1#s2] Release controls: guarantee and cost

*Session 2*

- Match a release to the control whose guarantee fits its use
- Measure what a control costs the analysis before choosing it
- Name the agreements, settings and output checks a control needs around it, and the risk that remains

Course map: Day 1 of 4, session 2 of 4

#### [day1#release-recall] Classification and secondary use set the conditions; this session chooses the control

*Recap from FN-106 and DS-207*

- **Classification (FN-106).** The level follows the impact of disclosure. Removing names does not lower it while people can still be singled out.
- **Secondary use (DS-207).** A legitimate purpose, the minimum necessary, and a request approved by the researcher's institution.

#### [day1#five-controls] Five controls, each with a different guarantee

*The controls a release can use*

| Control | What it guarantees | What defeats it |
| --- | --- | --- |
| **Pseudonymisation** | a code in place of direct identifiers; still personal data | the key, or the quasi-identifiers left beside the code |
| **De-identification** | each record hides among at least k on the chosen fields | uniform classes; fields nobody chose |
| **Aggregation** | no row-level data; no cell below a threshold | two tables that differ by a few people |
| **Differential privacy** | a bound on what any one person changes | more releases, each spending more |
| **Format-preserving masking** | look-alike identifiers that keep format and joins | the key; rare combinations of other fields |

#### [day1#measured-cost] Each control costs the analysis something you can measure

*Price a control on your own data*

| Control | Measured cost on the fund's data | Lab |
| --- | --- | --- |
| De-identification to k = 5 | birth date in five-year bands, 293 records suppressed | 2.1 |
| Aggregation at 10, district by gender by nationality | 43 of 235 cells, 184 approved applicants | 1.2 |
| Differential privacy at epsilon 0.5 | a mean error of 1.92 applicants per district | 2.2 |
| Format-preserving masking | none to the test system; a key to guard | 2.4 |

#### [day1#cost-lands-on-small-groups] A threshold's cost lands on the smallest groups

*Who pays the cost*

- **0%** of approved Saudi applicants lost at a threshold of 10
- **6.7%** of approved non-Saudi women lost
- **12.5%** of approved non-Saudi men lost

> Overall, under 1% of approved applicants disappear. The groups a fairness audit most needs (Day 3) lose the most.

#### [day1#five-safes] Data is one safe; projects, people, settings and outputs are the others

*The control is one of five safeguards*

| Safe | For the university study (R2) |
| --- | --- |
| **Projects** | a stated research purpose, approved by the institution |
| **People** | named researchers bound by an agreement that forbids linking |
| **Settings** | where the data is used: the university's server, or the fund's own |
| **Data** | de-identified to k = 5, measured |
| **Outputs** | tables checked for small cells before publication |

#### [day1#match-control] The use decides the control, and the control decides the risk left

*Fit the control to the release*

- Follow one applicant over years inside the fund: **pseudonymisation**
- Row-level records for an approved study: **de-identification**
- Once-a-year regional counts: **aggregation**
- Monthly district counts on a public dashboard: **differential privacy**
- A test copy for the new case system: **format-preserving masking**

- **Residual risk is part of the answer.** The yearly table can be differenced against last year's. The test copy is only as safe as its key.

#### [day1#check-control] Which control fits the monthly dashboard?

*Checkpoint*

**Question:** The director wants applicants per district on a public dashboard, refreshed every month. Some districts have fewer than ten applicants a month. Which control fits best?

- A. Pseudonymise the applicant numbers before counting
- B. Add calibrated noise to every count, at a stated epsilon
- C. Suppress every count below ten each month
- D. Publish masked rows and let readers count them

#### [day1#lab-1-2] Five releases, five controls

Lab 1.2 · 25 min

Choose a control for five releases, price aggregation on three candidate tables, and add the settings and residual risk to each choice.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_2_choose_release_controls.ipynb)

- [ ] Read the five releases and what each user needs (3 min)
- [ ] Match each release to a control and its guarantee (7 min)
- [ ] Price aggregation: the cells a threshold of 10 removes from three tables (6 min)
- [ ] Add the agreement, setting and output check each release needs (5 min)
- [ ] State the residual risk of each choice (4 min)
- [ ] ✱ Stretch: Rewrite the researcher's request so that it asks for the minimum necessary

### Session 3: Linkage attacks

#### [day1#s3] Linkage attacks

*Session 3*

- Explain how a linkage attack joins a release to an outside file
- Run a linkage on quasi-identifiers and measure its success
- Name what a successful link discloses

Course map: Day 1 of 4, session 3 of 4

#### [day1#linkage-attack] A linkage attack joins the release to a file that has names

*How a release without names is re-identified*

1. **1 · Release** study code, birth date, gender, postcode, income, decision
2. **2 · Outside file** name, birth date, gender, postcode
3. **3 · Join** on the shared fields
4. **4 · Unique match** a name attached to an income and a decision

> **In the lab.** A synthetic volunteers register published online: 9,000 people, 3,000 of whom applied to the fund.

#### [day1#linkage-result] Three ordinary fields re-identify 99% of the register's applicants

*Lab 1.3, the reference run*

- **3,042** register rows with exactly one match
- **99.2%** of the 3,000 applicants correctly named
- **97.8%** of claimed links are right

> **The 66 wrong links harm people too.** Someone who never applied is now believed to be on social security, or declined.

#### [day1#what-links-reveal] What the 3,042 named records disclose

*A link is the door, not the harm*

| Item | Value |
| --- | --- |
| Declined by the fund | 1,662 |
| On social security | 420 |
| Disability in household | 267 |

Plus the exact monthly income of every named person.

#### [day1#coarser-join] Coarsening one field cuts the links from 99% to 17%

*The lever that matters most*

| Join on | Claimed | Correct | Success | Precision |
| --- | --- | --- | --- | --- |
| birth date, gender, postcode | 3,042 | 2,976 | 99.2% | 97.8% |
| birth year, gender, postcode | 1,595 | 506 | 16.9% | 31.7% |

> **Takeaway.** Not zero, and two in three claimed links are now wrong: the attacker can no longer tell which ones to trust. Day 2 finishes the job with a hierarchy and a k.

#### [day1#background-knowledge] Assume the attacker knows someone who applied

*Who the attacker is*

- **Prosecutor.** Knows a specific person is in the release and looks for their row.
- **Journalist.** Has an outside file and links whoever links; does not know who applied.
- **Insider.** A relative or colleague who knows exact values: birth date, household size, sector.

#### [day1#check-which-field] Which change stops most of the links?

*Checkpoint*

**Question:** Release A links 99% of the register's applicants on birth date, gender and postcode. The researcher needs household size and approval by region. Which single change cuts the links most while keeping her question answerable?

- A. Replace the birth date with an age band
- B. Remove gender
- C. Replace the study code with a new random code
- D. Round income to the nearest 1,000 riyals

#### [day1#lab-1-3] Link the release to the register

Lab 1.3 · 25 min

Re-identify applicants by linking a release to a synthetic public register.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_3_re_identify_applicants.ipynb)

- [ ] Load the release and the register (3 min)
- [ ] Join on birth date, gender and postcode (7 min)
- [ ] Keep unique matches and score them against the truth key (7 min)
- [ ] What the links reveal (5 min)
- [ ] Try a coarser join (3 min)
- [ ] ✱ Stretch: Link on the district in place of the postcode and compare the success

### Session 4: Measuring disclosure risk

#### [day1#s4] Measuring disclosure risk

*Session 4*

- Compute equivalence classes, uniqueness and k for a release
- Compare candidate releases by record-level risk
- Explain why k alone misses attribute disclosure

Course map: Day 1 of 4, session 4 of 4

#### [day1#equivalence-class] An equivalence class is everyone who looks the same on the quasi-identifiers

*Risk without an outside file*

| age band | gender | region | nationality | class size |
| --- | --- | --- | --- | --- |
| 31-40 | F | Region R12 | Saudi | 1,410 |
| 41-50 | M | Region R13 | Saudi | 409 |
| 51-60 | F | Region R02 | Non-Saudi | 1 |

- The **class size** is how many people a record hides among
- A class of 1 is a **unique** record
- The release's **k** is its smallest class

#### [day1#three-releases-risk] The same 60,000 people, three very different risks

*Lab 1.4, the reference run*

| Release | Quasi-identifiers | Unique | Below 5 | Average risk |
| --- | --- | --- | --- | --- |
| A | birth date, gender, postcode | 59,458 | 100% | 0.996 |
| B | birth year, gender, district, nationality | 2,152 | 14.3% | 0.129 |
| C | age band, gender, region, nationality | 7 | 0.1% | 0.004 |

All three have k = 1.

#### [day1#k-is-a-floor] k is a floor for the most exposed person, not an average

*What k tells you*

- **k = 5**: every record hides among at least five
- One unique record makes k = 1 for the whole release
- Report k with the **share below the target** and the **average risk**
- The fund's target in this course: **k of at least 5**

- **Average risk.** The mean of one over the class size: the chance that a prosecutor picks the right record. Release C: 0.004. Its maximum is still 1.

#### [day1#attribute-disclosure] A class of five that all share one value discloses it to anyone who finds the class

*When k is met and the harm happens anyway*

- **Homogeneity.** In release B, 661 of 3,241 classes of five or more have a single social security value (Lab 1.4 stretch).
- **l-diversity.** Ask every class to hold at least l different values of the sensitive attribute. A partial fix: two values can still be "yes" and "almost yes".

#### [day1#tools-for-risk] Write it in pandas to see the mechanism, then use a tool for the release

*Tools for disclosure risk*

```python
# file: python
sizes = df.groupby(qi)[qi[0]].transform("size")
unique   = (sizes == 1).sum()
k        = sizes.min()
below_5  = (sizes < 5).mean()
avg_risk = (1 / sizes).mean()
```

- **ARX.** A desktop and Java tool: hierarchies, k, l, t, risk models and utility.
- **sdcMicro.** An R package for statistical disclosure control with risk and utility measures.

#### [day1#check-k] Which release is safer?

*Checkpoint*

**Question:** Release B and release C both have k = 1. B has 2,152 unique records and C has 7. Are they equally risky, the data protection officer asks?

- A. Yes: both have k = 1, so both expose someone
- B. B is safer because its birth year and district are more precise
- C. C is far safer, but neither meets k of five until the small classes are treated
- D. C is safe to release as it is, since seven records is negligible

#### [day1#lab-1-4] Uniqueness and k for three releases

Lab 1.4 · 25 min

Compute unique quasi-identifier combinations and k for three candidate releases.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D1_4_compute_unique_quasi.ipynb)

- [ ] Build the three candidate releases (5 min)
- [ ] Equivalence class sizes (6 min)
- [ ] Unique records, k and records below five (7 min)
- [ ] Average re-identification risk (4 min)
- [ ] Pick the release to treat (3 min)
- [ ] ✱ Stretch: Measure the l-diversity of social security status in release B

#### [day1#wrap-up] Find the personal data, then measure how identifying it still is

*Day 1 · Three things to keep*

- **Detect, then measure the detector.** The fund's own formats need their own rules, with recall and precision on a labelled sample.
- **No names is not anonymous.** Three ordinary fields linked 99% of the register's applicants to their income and decision.
- **Report risk with numbers.** Unique records, k, the share below five and the average risk, together.

#### [day1#next] Release with less risk

*Tomorrow · Day 2*

- Treat release A to k of at least five and measure what the analysis loses
- Publish district counts with differential privacy, at three budgets
- Beat a minimum-group rule by differencing, then defend it
- Mask a test copy that keeps formats and joins, and measure an output filter
- Before tomorrow: rerun Lab 1.4 if it did not finish; Lab 2.1 starts from the supplied release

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

#### [day2#hierarchies] Each quasi-identifier climbs its own hierarchy, one level at a time

*Generalisation*

| Level | birth | place |
| --- | --- | --- |
| 0 | birth date 1989-10-20 | postcode 10900 |
| 1 | birth year 1989 | district DL-07 |
| 2 | five-year band 1985-1989 | region R12 |
| 3 | ten-year band 1980-1989 |  |

Every level up merges classes. The anonymisation guideline names this technique: specific values replaced by more general ones, such as ages in bands.

#### [day2#lattice-search] Search the lattice for the least general node that meets the target

*Lab 2.1, the reference run*

| Records below five | postcode | district | region |
| --- | --- | --- | --- |
| birth date | 60,000 | 60,000 | 59,870 |
| birth year | 41,404 | 8,576 | 1,744 |
| five-year band | 13,488 | 1,728 | 293 |
| ten-year band | 7,669 | 738 | 84 |

- Rule: suppress at most **1%** of records
- Least general node that meets it: **five-year band and region**
- 293 records left to suppress

#### [day2#suppression] Suppress the records still below five, and log how many

*The last step*

- **59,707** records kept
- **293** suppressed (0.49%)
- **k = 5** every record hides among five

> **What goes wrong.** The suppressed records are not random. They are the rare combinations: mostly non-Saudi applicants in small regions. The cost of the control lands on the smallest groups.

#### [day2#utility-cost] The three key statistics moved by at most 1%

*What the analysis lost*

| Statistic | Before | After | Change |
| --- | --- | --- | --- |
| Approval rate, women | 0.5056 | 0.5054 | -0.04% |
| Approval rate, men | 0.4266 | 0.4265 | -0.02% |
| Mean income, Region R10 | 8,211 | 8,128 | -1.01% |
| Mean income, Region R12 | 8,313 | 8,313 | 0.00% |
| Mean household size, non-Saudi | 4.526 | 4.517 | -0.20% |

#### [day2#linkage-after] The same register now links nobody to a single record

*The attack, rerun*

**99.2% → 0** register applicants linked to exactly one record, before and after treatment

- **Identity disclosure.** Blocked for this outside file: every match now has at least five candidates.
- **Attribute disclosure.** Not blocked: a class of five that all declined still tells the attacker the decision.

#### [day2#k-limits] k protects the fields you chose against the attacks you imagined

*When k-anonymity is not enough*

- **Homogeneity.** Everyone in the class shares the sensitive value.
- **Background knowledge.** The attacker knows a field you did not treat as a quasi-identifier.
- **Repeated releases.** Two treated versions of the same table, intersected, shrink the classes.

> **Takeaway.** Treat row-level releases as personal data under an agreement, even at k of five. For published numbers, use a control with a guarantee: Session 2.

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

#### [day2#dp-promise] The output barely depends on whether any one person is in the data

*Differential privacy*

- Two datasets that differ by **one applicant**
- A randomised release gives almost the same **distribution of outputs** on both
- **Epsilon** bounds "almost": smaller epsilon, closer distributions, more privacy
- It holds whatever the attacker knows, including every other record

- **What it does not promise.** That nothing about the population is learnt. A count shows that a district has many approvals; that is the point of publishing it.

#### [day2#sensitivity] Noise is scaled to the most one person can change the answer

*How much noise*

1. **1 · Sensitivity** adding one applicant changes one district count by 1
2. **2 · Scale** sensitivity divided by epsilon
3. **3 · Noise** drawn from a Laplace distribution with that scale

- **epsilon 1.** scale 1: typical error about one applicant
- **epsilon 0.5.** scale 2
- **epsilon 0.1.** scale 10: typical error about ten

#### [day2#opendp-code] The library builds the measurement and tells you what it spends

*Lab 2.2 in five lines*

```python
# file: python
import opendp.prelude as dp
dp.enable_features("contrib")
domain = dp.vector_domain(dp.atom_domain(T=int), size=59)
meas = dp.m.make_laplace(domain, dp.l1_distance(T=int), scale=1 / eps)
released = meas(counts)          # 59 noisy counts
meas.map(d_in=1)                 # the epsilon spent when one person changes
```

> **Check the claim with the library.** `map` computes the privacy loss from the domain, the distance and the scale. Never trust an epsilon typed in a report.

#### [day2#error-by-budget] Ten times less budget costs about ten times more error

*Lab 2.2, the reference run*

| epsilon | Mean absolute error | 95th percentile | Relative error, ten smallest districts |
| --- | --- | --- | --- |
| 0.1 | 9.98 | 30 | 16.0% |
| 0.5 | 1.92 | 6 | 3.1% |
| 1.0 | 0.85 | 3 | 1.5% |

59 districts, 27,189 approved applicants, smallest district 36. 300 repeated releases per budget.

#### [day2#recommend-budget] Choose the smallest budget that meets the accuracy the use needs

*From a curve to a decision*

- The use: a dashboard that compares districts
- The rule agreed with the director: typical error under **5%** in the smallest districts
- 0.1 fails (16%), **0.5 meets it (3.1%)**, 1.0 meets it with margin
- Recommendation: **epsilon 0.5 per release**

- **The budget is per release.** Each refresh spends it again: accounting for many releases is DS-405. Session 3 shows what exact releases leak.

#### [day2#post-processing] Anything computed from a released value spends no more budget

*After the noise*

- **Clamp.** Negative counts set to zero.
- **Round.** Whole numbers for a dashboard.
- **Aggregate.** Regional totals summed from district counts.

> **What goes wrong.** Recomputing from the true data "to fix" a strange noisy value is not post-processing. It spends budget, usually without anyone noticing.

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

*Recap from DS-207*

- **What DS-207 set up.** Suppress cells below a threshold, then suppress complementary cells so totals cannot give them back.
- **What this session adds.** Answers that each pass the rule, and differ from each other by one person.

#### [day2#pair-differs-by-one] Two allowed answers that differ by one person reveal that person

*The attack*

| Query | Applicants | Approved |
| --- | --- | --- |
| District DH-06 | 1,344 | 612 |
| District DH-06, without men born on 10 July 1966 | 1,343 | 612 |
| Difference: the neighbour | 1 | 0: declined |

- The attacker knows the neighbour's district, gender and birth date, and that he applied
- Lab 2.3 recovers the decision of **20 of 20** targets; no query is refused

#### [day2#differencing] Two exact counts can each pass the small-cell rule and still differ by one family

*Two dashboard refreshes, one week apart*

| District DG-05 | Refresh of 21 June | Refresh of 29 June | Difference |
| --- | --- | --- | --- |
| Applications | 246 | 247 | 1 |
| Approved | 108 | 109 | 1 |

- The smallest approved cell in either refresh is 36: "suppress below 5" removes nothing
- A neighbour knows one family in DG-05 applied that week. The pair tells her it was **approved**
- The risk is in the difference, which nobody published and nobody checked

#### [day2#tracker] A tracker isolates anyone using answers about thousands

*Padding the query*

- approved(target **or** all men) + approved(target **or** no men) − approved(everyone) = approved(target)

- Each of the three queries covers more than 20,000 applicants
- No two of them differ by fewer than 20,000 people
- Denning, Denning and Schwartz showed in 1979 that almost any database with a minimum-group rule has such a tracker

#### [day2#overlap-audit] Audit each new query against every answer already given

*Defence 1*

- Refuse a query whose difference from any earlier answer is 1 to 9 people
- Stops all 20 pair attacks: the second query is refused
- Refuses **12 of 177** honest queries: a district's total after its Saudi count, where its non-Saudi group is small

- **What it cannot see.** The tracker: no pair is close. Answers given to other users, or released elsewhere, unless the audit holds them all.

#### [day2#noise-against-differencing] Noise turns the difference into close to a coin toss

*Defence 2*

- **100%** attacker right on exact answers (20 of 20)
- **56.4%** right when each answer carries noise at epsilon 0.5 (4,000 guesses)

> **Same question, same answer.** Otherwise the attacker asks a hundred times and averages the noise away. Accounting for many noisy releases under one budget is DS-405.

#### [day2#differencing-defence] Each defence stops part of the attack and costs something

*Choosing a defence*

| Defence | Stops | Costs |
| --- | --- | --- |
| **Fixed tables** | new cuts on request | an audit of each new table against everything published |
| **Rounding to 5** | most differences of one | some differences still cross a boundary and show exactly |
| **Overlap audit** | pairs of close queries | refused honest queries; trackers pass; every answer kept |
| **Noise** | pairs and trackers alike | a few applicants of error in every answer |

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

#### [day2#test-copy-request] A test copy must pass the validators and keep the joins, with no real identifier

*The developers' request*

- **Random strings.** Fail the validators and break every join to payments.
- **A keyed hash.** Keeps joins, loses the format, and two values can collide.
- **Format-preserving masking.** Keeps format, check digit and joins; reversible only with the key.

#### [day2#fpe-how] A keyed permutation of the digits: same input, same output, never two alike

*Format-preserving masking*

| Identifier | Real | Masked |
| --- | --- | --- |
| Applicant number | `YH-016392` | `YH-910767` |
| Case reference | `YC-2024-016392-1` | `YC-2024-910767-1`, check digit recomputed |
| National identifier | `SYN2362178` | `SYN2060389` |

- The case serial is the applicant's, so it is masked the same way: the relation survives
- The key stays with the data protection officer, never in the test system

#### [day2#reserved-range] Move masked values into a range no real record uses

*Avoid look-alikes of real records*

- **0** masked applicant numbers equal a real one: real numbers start with 0, masked ones with 9
- **324** masked national identifiers equal another applicant's real one: the range is shared

> Reserve a test range wherever the format allows, and check for look-alikes where it does not.

#### [day2#verify-masked-copy] Three tests a masked copy must pass, and one fact it cannot change

*Verify before handing over*

| Test | Result in Lab 2.4 |
| --- | --- |
| The case system's validators pass | 100% of three identifiers |
| Joins hold | 8,000 of 8,000 payments join their applicant |
| No original value remains | 0 real applicant numbers; notes dropped |

> **Still personal data.** The key reverses it, and 59,458 of 60,000 records stay unique on birth date, gender and postcode.

#### [day2#output-filter] An output filter scans every report, export, label and drafted reply

*The last check before anything leaves*

1. **Draft** a report, an export, a label, a reply
2. **Filter** Lab 1.1's rules, a name list, small cells
3. **Decide** pass, redact or block

> The filter catches what the release controls did not: an analyst's slip, a free-text field, a draft written with an assistant.

#### [day2#filter-measured] Seeded outputs show what the filter misses before real ones do

*Measure the filter like a detector*

| Filter | Recall | Precision | Missed |
| --- | --- | --- | --- |
| Official formats only | 92% | 100% | 8 mobiles with spaces, 3 numbers without a hyphen |
| Tolerant of typed variants | 100% | 100% | none |

300 drafts: 138 seeded with personal data, 49 with look-alikes such as payment batches and office codes.

#### [day2#block-or-redact] Redact only when the identifier is the only personal part

*Block or redact*

| Output | Action | Because |
| --- | --- | --- |
| Export row | **block** | the rest of the row still describes the person |
| Report | **block** | a person in a report means the analysis went wrong |
| Label | redact | the count stays useful without the identifier |
| Reply | redact | the reference is the only personal part |

#### [day2#check-masking] Is the masked test copy anonymised?

*Checkpoint*

**Question:** The masked copy passes every validator, keeps all 8,000 payment joins and holds no real applicant number. The project manager wants to call it anonymised and give a contractor access. What do you answer?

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

- Fairness metrics for the screening model by gender, region and nationality, with intervals, and one intersection
- Two fairness criteria that cannot both hold, and how to choose
- Two mitigations and their cost, then a year of output reviews after release
- Before tomorrow: recall how AE-201 read a model's errors by slice, with counts and intervals

## Day 3: Audit for fairness

Fairness metrics, conflicting criteria, mitigation and oversight after release

#### [day3#title] Audit for fairness

*SDAIA Academy · Responsible Data Science: Privacy, Fairness and Documentation*

Day 3: Fairness metrics, conflicting criteria, mitigation and oversight after release

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-309

#### [day3#agenda] Audit for fairness

*Today*

- **Session 1 · Fairness metrics by group and intersection**: From AE-201's errors by slice to selection rate, false negative rate and precision by group and intersection, with intervals and counts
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

#### [day3#two-errors] For a support decision, the two errors do different harm

*What an audit counts*

- **False negative.** An eligible applicant declined by the model. The harm the fund exists to prevent. **FNR** = missed eligible / all eligible.
- **False positive.** Support passed to someone not eligible. A cost to the fund, caught later by an officer. **FPR** = wrongly passed / all not eligible.

In the reference data: 12,000 reviewed applications, 6,341 eligible, 5,280 passed by the model at a threshold of 0.5.

#### [day3#recap-intervals] AE-201 read a model's errors by slice; here every slice gets the fairness metrics

*Recap from AE-201*

- Every rate gets an **interval** and its count
- A rate from 2,413 eligible women is precise; from 4, a guess
- New today: four metrics per slice, one per fairness criterion, and a gap with its own interval

- **Same 50% rate.** From 200 eligible: 43% to 57%. From 4 eligible: 15% to 85%.

#### [day3#wilson] For a small group, use the Wilson interval, not the rate ± 2 standard errors

*The interval for a rate*

```python
# file: python
def wilson(k, n, z=1.96):
    p = k / n
    centre = (p + z*z / (2*n)) / (1 + z*z / n)
    half = (z / (1 + z*z / n)) * math.sqrt(
        p * (1 - p) / n + z*z / (4*n*n))
    return centre - half, centre + half
```

| Missed of eligible | p ± 1.96 SE | Wilson |
| --- | --- | --- |
| 100 of 200 | 43 to 57% | 43 to 57% |
| 3 of 4 | 33 to 117% | 30 to 95% |
| 0 of 8 | 0 to 0% | 0 to 32% |

> **Why.** Wilson stays inside 0 to 100%, even for small counts.

#### [day3#three-criteria] Four criteria, each reasonable, each equalising something different

*Four metrics, four criteria*

| Criterion | Metric equal across groups | Plain words |
| --- | --- | --- |
| **Demographic parity** | selection rate | pass the same share of each group |
| **Equal opportunity** | false negative rate | miss eligible people equally often |
| **Equalised odds** | false negative and false positive rates | both errors equal |
| **Predictive parity** | precision | a pass is equally reliable for each group |

#### [day3#by-gender] By gender, misses are equal; selection and false positives are not

*Lab 3.1, the reference run*

| Group | n | Selection | FNR (95% interval) | FPR | Precision |
| --- | --- | --- | --- | --- | --- |
| Women | 4,040 | 50.0% | 22.7% (21.0 to 24.4) | 9.6% | 92.3% |
| Men | 7,960 | 40.9% | 22.8% (21.6 to 24.2) | 5.6% | 93.0% |
| Non-Saudi | 896 | 43.5% | 28.6% (24.8 to 32.6) | 6.5% | 93.6% |
| Saudi | 11,104 | 44.0% | 22.3% (21.2 to 23.4) | 6.8% | 92.7% |

#### [day3#intersection] Non-Saudi women are missed most, and gender alone hides it

*Slice by two attributes at once*

| Item | Value |
| --- | --- |
| Women, non-Saudi | 29.8% |
| Men, non-Saudi | 26.9% |
| Men, Saudi | 22.6% |
| Women, Saudi | 21.7% |

False negative rate. Non-Saudi women: 295 eligible, interval 24.9% to 35.3%.

#### [day3#small-cells] Each extra attribute splits the data until the rates mean nothing

*How far to slice*

**23 of 52** region by gender by nationality cells with fewer than 30 eligible applicants

- **Region R02, non-Saudi women.** 4 eligible, 3 missed: FNR 75%, interval 30% to 95%. Report "too few to estimate (4)", not 75%.

> **What goes wrong.** Fifty-two cells, one of them extreme by chance, and a headline about Region R02. Many comparisons produce false alarms; small cells produce loud ones.

#### [day3#finding-sentence] A gap between two groups gets its own interval, with both counts

*Reporting a criterion's gap*

| Criterion | Gap | Points | 95% interval |
| --- | --- | --- | --- |
| Demographic parity | selection, women minus men (4,040 and 7,960) | +9.1 | +7.2 to +11.0 |
| Equal opportunity | FNR, non-Saudi women minus everyone else (295 and 6,046 eligible) | +7.4 | +2.4 to +13.0 |
| Predictive parity | precision, women minus men (2,022 and 3,258 passed) | -0.7 | -2.2 to +0.7 |

> **What is not claimed:** a cause. A metric shows that a gap exists, not why.

#### [day3#calibration-pointer] Calibration by group and explanations are DS-305

*What this audit does not cover*

- Today: errors at the decision threshold, by group
- Not today: whether a score of 0.7 means the same chance for every group (calibration)
- Not today: why a particular applicant was scored low (explanation)

- **Next course.** DS-305 Uncertainty, Interpretability and Model Validation takes both further.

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

#### [day3#base-rates-differ] Eligibility is more common among women applicants than among men

*The fact that forces a choice*

| Item | Value |
| --- | --- |
| Women | 59.7% |
| Men | 49.3% |

- Share eligible after full review (Lab 3.2)
- Women applicants are more often heads of lower-income households in this data
- When base rates differ, a model that is not perfect cannot satisfy all criteria at once

#### [day3#at-one-threshold] At one threshold, misses are equal and selection is not

*Lab 3.2, the reference run*

| Threshold 0.5 for all | Selection | FNR | Precision |
| --- | --- | --- | --- |
| Women | 50.0% | 22.7% | 92.3% |
| Men | 40.9% | 22.8% | 93.0% |
| Gap | +9.1 pts | -0.2 pts | -0.7 pts |

Equal opportunity holds almost exactly; demographic parity does not.

#### [day3#force-parity] Equal selection makes the model miss eligible women far more often

*Force demographic parity*

| Equal selection (thresholds 0.620 and 0.432) | Selection | FNR | Precision |
| --- | --- | --- | --- |
| Women | 44.0% | 30.9% | 93.8% |
| Men | 44.0% | 18.5% | 91.4% |
| Gap | 0 | +12.4 pts | +2.4 pts |

> **The trade.** One gap closes, another opens. Here the gap that opens is in the harmful error.

#### [day3#choose-by-harm] Choose the criterion from the decision and the harm of each error

*How to choose*

- SDAIA's AI Ethics Principles ask that fairness metrics be chosen at design time from the kind of decision and the harm and benefit of correct and incorrect predictions
- The model allocates **support by need**; the harmful error is the **missed eligible applicant**
- So: **equal opportunity**, with the selection gap explained by need

- **When parity fits.** When need is believed equal and the labels are suspect, or when a fixed opportunity is shared out.

#### [day3#check-criterion] Which criterion for a support decision?

*Checkpoint*

**Question:** The screening model decides who is passed to an officer for housing support. Eligible applicants are more common among women. The director asks which fairness criterion the fund should commit to.

- A. Equal false negative rates: miss eligible applicants equally in each group
- B. Equal selection rates: pass the same share of women and men
- C. All three criteria at once, to be safe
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

#### [day3#review-schedule] What is reviewed, how often, from which data, by whom

*The schedule the fund agreed*

| Review | How often | Read from | Owner |
| --- | --- | --- | --- |
| Selection rate and missing-income share by group | monthly | every scored application | the fund's data scientist |
| FNR by group | quarterly | an audit sample drawn by lot, reviewed in full | the internal auditor |
| A trigger fired | within two weeks | the review above | the modelling lead; the director decides |

#### [day3#noise-in-small-groups] In a small group, a month's rate swings by chance alone

*Before choosing a trigger*

- **36% to 59%** monthly selection rate of non-Saudi women in the six months before anything changed (about 90 a month)
- **49% to 55%** the same months for Saudi women (about 750 a month)

#### [day3#two-trigger-rules] The rule with intervals is a month slower and never fires at noise

*Two trigger rules on one year*

| Rule | Fired | False alarms | First true alarm |
| --- | --- | --- | --- |
| A: one month more than 5 points below baseline | 10 | 5 | February 2026 |
| B: two months pooled, interval below the baseline's | 4 | 0 | March 2026 |

> A trigger that fires at noise is soon ignored, and then it misses the real change.

#### [day3#inputs-beside-outputs] The cause showed in the inputs in the first month

*Read inputs beside outputs*

| Item | Value |
| --- | --- |
| Jul to Jan, highest month | 33% |
| February 2026 | 51% |
| March to June, lowest month | 59% |

Share of non-Saudi women applicants with no recorded income, by month.

#### [day3#audit-sample-by-group] An audit sample drawn by lot shows who was wrongly declined

*Only reviewed cases measure misses*

| Non-Saudi women, audit sample | Eligible | FNR | 95% interval |
| --- | --- | --- | --- |
| Q1 (Jul to Sep 2025) | 100 | 22.0% | 15.0 to 31.1 |
| Q2 | 101 | 23.8% | 16.5 to 32.9 |
| Q3 | 85 | 35.3% | 26.0 to 45.9 |
| Q4 (Apr to Jun 2026) | 96 | 52.1% | 42.2 to 61.8 |

50 per group a month gives about ±10 points a quarter; ±5 needs about 190 a month.

#### [day3#user-training] Officers learn what the score is for, where it is weaker, and when not to rely on it

*Training the people who use the score*

| The note covers | For the screening model |
| --- | --- |
| Intended use | it orders the officer's queue; the officer decides every application |
| Per-group limits | misses eligible non-Saudi women more often; worse when income is missing |
| Do not rely on it | when income is missing, for household types it rarely saw, after a form or rule change |
| What to report | any case the officer thinks it got wrong |

DS-207: automation bias is why the officer reviews; this note is what they review with.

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

*Mitigation*

- **Before: pre-processing.** Change the training data: **reweighting**, resampling, relabelling, fixing a feature.
- **During: in-processing.** A constraint in the fitting, such as Fairlearn's reductions. Named here, not practised.
- **After: post-processing.** Change the decision rule: **a threshold per group**.

#### [day3#reweighting] Reweighting makes group and label independent in the training data

*Pre-processing*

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

- Rare combinations, such as approved non-Saudi women, weigh more
- The weights average 1
- It can only fix what the **labels' balance** causes

#### [day3#group-thresholds] A threshold per group, tuned on one half and reported on the other

*Post-processing*

- Target: each group's FNR equal to the overall 22.5%
- Tuned thresholds: non-Saudi women 0.468, Saudi women 0.511, non-Saudi men 0.470, Saudi men 0.499
- Reported on reviewed applications not used to tune

- **A legal question, not only a technical one.** The rule now uses gender and nationality at the moment of decision. The data protection officer and legal counsel decide whether that is allowed and how it is explained.

#### [day3#mitigation-results] Thresholds narrow the gap a little; reweighting barely moves it

*Lab 3.4, the reference run*

| Reported on 6,050 reviewed applications | Accuracy | Largest FNR gap | FNR, non-Saudi women |
| --- | --- | --- | --- |
| Baseline | 84.5% | 12.9 pts | 34.9% |
| Reweighting | 84.5% | 12.6 pts | 34.9% |
| Group thresholds | 84.5% | 10.0 pts | 32.2% |

> **Accuracy did not fall.** The cost here is not accuracy: it is a rule that uses protected attributes, and a gap that remains.

#### [day3#recommendation] Fix the source, use thresholds only as an interim, and say what remains

*The audit's recommendation*

1. **1 · Source** verify or impute income properly; net income for the self-employed
2. **2 · Interim** group thresholds, if legally approved, with officer review of declines
3. **3 · Monitor** scheduled output reviews by group, with an audit sample drawn by lot

#### [day3#check-mitigation] Which mitigation would you recommend?

*Checkpoint*

**Question:** Reweighting moved the FNR gap from 12.9 to 12.6 points. Group thresholds moved it to 10.0, at the same accuracy. The gap comes mostly from missing and mis-recorded income. What do you recommend to the director?

- A. Group thresholds as the permanent fix, since accuracy did not fall
- B. Fix income recording first; thresholds only as an approved interim measure
- C. Reweighting, because pre-processing is always preferable
- D. Neither, since the gap is not closed completely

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

- The datasheet of the de-identified release, filled from its log
- The screening model's intended use and its performance by group
- Four risks scored from measured evidence on the national framework's scales
- A peer's fairness claim rerun, and the choices that changed it

## Day 4: Document and assess

Datasheets, intended use and per-group performance, risk scores from evidence, and a fairness claim rerun

#### [day4#title] Document and assess

*SDAIA Academy · Responsible Data Science: Privacy, Fairness and Documentation*

Day 4: Datasheets, intended use and per-group performance, risk scores from evidence, and a fairness claim rerun

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-309

#### [day4#agenda] Document and assess

*Today*

- **Session 1 · Datasheets**: What a datasheet of a de-identified release must answer, filled from the release log
- **Session 2 · Intended use and per-group performance**: Starting from AE-201's model card: the intended and out-of-scope uses, performance by group and intersection with counts and intervals, and the fairness criterion with its cost
- **Session 3 · Risk scores argued from evidence**: Applying the national framework's scales from FN-106 and the impact assessment from DS-207: each likelihood, impact, treatment and residual risk argued from a measured number
- **Session 4 · Evidence behind a fairness claim**: A colleague's fairness claim rerun from their notebook and data: what evidence the claim needs, and the undocumented choices that changed it

#### [day4#review-day3] Gender alone shows no gap. Is the model fair?

*Review of Day 3*

**Question:** The modelling lead reports that eligible women and men are missed at 22.7% and 22.8%, and proposes to close the audit.

- A. Not shown: the intersection of gender and nationality must be checked too
- B. Yes: equal false negative rates by gender meet equal opportunity
- C. No: the selection rates by gender must also be equal
- D. Not until every region by gender by nationality cell is estimated

### Session 1: Datasheets

#### [day4#s1] Datasheets

*Session 1*

- List what a datasheet of a de-identified release must answer
- Fill each answer from a log, not from memory
- Test a datasheet for completeness

Course map: Day 4 of 4, session 1 of 4

#### [day4#why-document] A file without its documentation invites the wrong use

*What a recipient cannot see*

- The researcher receives 59,707 rows: she cannot see the **293 suppressed** records
- She cannot see that income is **as recorded**, overstated for the self-employed
- She cannot see that the officer decision is **historical**, not a reviewed outcome

- **The datasheet answers.** Why the data exist, what is in them, how they were made and treated, what risk remains, and what they must not be used for.

#### [day4#datasheet-sections] Seven sections, two of them for de-identified data

*The sections*

- **Motivation.** Who asked, for what purpose, who approved.
- **Composition.** Records, fields released and removed.
- **Collection.** The source and what its fields really record.
- **De-identification.** Risk before, treatment, risk after, utility.
- **Residual risk.** What the treatment does not cover.
- **Uses · Maintenance.** Two sections: allowed and forbidden uses; contact and code.

#### [day4#from-the-log] Fill the datasheet from the release log, never from memory

*Where the numbers come from*

| Release log entry | Value |
| --- | --- |
| Unique on birth date, gender and postcode, before | 59,458 |
| Linkage success, before | 99.2% |
| Suppressed (rule: at most 1%) | 293 |
| k after treatment · links claimed | 5 · 0 |
| Largest change: mean income, Region R10 | -1.01% |

#### [day4#k-needs-context] "k = 5" means little without what it was measured on

*One number is not a guarantee*

- The **quasi-identifiers**: birth band, gender, nationality, region
- The **suppression**: 293 records, and who they were
- What k does **not** cover: a class that shares one income or one disability value

- **Residual risks in the log.** Attribute disclosure in classes with one value; outside files holding other fields; suppression falling on non-Saudi applicants in small regions.

> **What goes wrong.** A datasheet that says "anonymised" and stops there. The extract is still personal data and stays Restricted.

#### [day4#cannot-rerun] Name what a reader still cannot rerun, and why

*The honest last section*

- **The treatment.** The source stays inside the fund. Acceptable: the code and seed 309 are named.
- **The linkage test.** Needs the register and the truth key, which the fund keeps for audit.
- **The study codes.** Only the data protection officer holds the mapping, by design.

#### [day4#check-datasheet] What must the residual risk section say?

*Checkpoint*

**Question:** The data scientist's draft says: "k = 5 was reached, so the extract is anonymous and no risk remains." The data protection officer sends it back.

- A. That k should be raised to 10 before release
- B. That the sharing agreement makes residual risk irrelevant
- C. That 99.2% of applicants can still be linked
- D. The risks k does not cover, and that the extract is still personal data

#### [day4#lab-4-1] The datasheet of the release

Lab 4.1 · 25 min

Write the datasheet for the de-identified release.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_1_write_datasheet_de.ipynb)

- [ ] Read the release log (4 min)
- [ ] Fill the composition and collection sections (7 min)
- [ ] Fill the de-identification and residual risk sections (7 min)
- [ ] Run the completeness check (5 min)
- [ ] Name what a reader still cannot rerun (2 min)
- [ ] ✱ Stretch: Add the distribution terms for the researcher: licence, retention and destruction

### Session 2: Intended use and per-group performance

#### [day4#s2] Intended use and per-group performance

*Session 2*

- Write the intended use as a decision, a population and a threshold, and the out-of-scope uses someone will try
- Report performance by group and intersection with counts and intervals, against the outcome that matters
- State the fairness criterion, the remaining gap and what the mitigation costs

Course map: Day 4 of 4, session 2 of 4

#### [day4#card-recall] AE-201 wrote a model card; an audit leans on two of its sections

*Recap from AE-201*

- Model details, metrics, caveats: as in AE-201
- **Intended use**: the decision, the population, the threshold
- **Per-group performance**: groups and intersections, with counts and intervals
- Plus a **fairness** section: the criterion, the gap, the cost

- **The model today.** No card: only a validation report the audit could not reproduce.

#### [day4#intended-use] State the decision, the population and the threshold, not a purpose

*Intended use*

| Part | The screening model |
| --- | --- |
| **Decision supported** | the order in which officers review applications; every decision is an officer's |
| **Population** | applicants to this housing support programme, all regions, applications of 2023 to 2026 |
| **Threshold** | 0.5 marks "likely eligible"; a lower score never declines without review |

> **What goes wrong.** "Supports eligibility decisions." Every later use fits that sentence, including the ones the audit warns against.

#### [day4#which-accuracy] Report accuracy against what really happened, not against officers

*Metrics against the right outcome*

- **88.1%** validation report: agreement with officers in Regions R12 and R08
- **84.8%** the card: against the reviewed outcome of 12,000 applications

> **What goes wrong.** Copying the vendor's number into the card. It measured agreement with biased labels, in two regions.

#### [day4#results-table] Per-group performance includes the intersection, with counts and intervals

*Quantitative analyses*

| Group | Eligible | FNR | 95% interval |
| --- | --- | --- | --- |
| Women · Men | 2,413 · 3,928 | 22.7% · 22.8% | overlap |
| Women, non-Saudi | 295 | 29.8% | 24.9 to 35.3 |
| Region R11 | 282 | 31.6% | 26.4 to 37.2 |
| Men, non-Saudi | 216 | 26.9% | 21.4 to 33.1 |

#### [day4#per-group-limits] Turn the table into limits a user can act on

*Per-group performance, for the user*

- **61% · 21%** eligible applicants scored below 0.5 when income is missing · when it is recorded (332 · 6,009 eligible)
- **65%** of eligible self-employed applicants scored below 0.5 (774 eligible)

> The card says when not to rely on the score, in the terms an officer sees on the screen: missing income, self-employment.

#### [day4#card-fairness] State the criterion, the gap, the mitigation, and what it costs

*The fairness section*

Prompt for Model card, Fairness:

```text
Held to equal opportunity: equal false negative rates, because the harmful error is declining an eligible applicant. Largest group gap 12.9 points; group thresholds reduce it to 10.0 at the same accuracy, using gender and nationality, which needs approval. The lasting fix is verified income.
```

#### [day4#out-of-scope] Out-of-scope uses are the ones someone will try

*Limits*

- Declining an application **without an officer's review**
- Scoring applications for **another programme**
- Ranking applicants against each other for a **fixed budget**

- **Caveats.** Trained on officers' past decisions. Weaker when income is missing and for the self-employed; validated originally in two regions only.

#### [day4#check-card] A card that passes every section check

*Checkpoint*

**Question:** The modelling lead's card has all seven sections. Its results table shows gender and region, each with intervals. The internal auditor rejects it.

- A. The card omits the validation report's 88.1%
- B. It does not estimate every region by gender cell
- C. It hides the largest gap, which is in gender by nationality
- D. The gap is not closed, so the card cannot be filed

#### [day4#lab-4-2] The screening model's intended use and per-group results

Lab 4.2 · 25 min

Write the intended-use and per-group performance sections of the screening model's card, with the fairness criterion and its cost.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_2_write_model_card.ipynb)

- [ ] Model details and intended use (5 min)
- [ ] The disaggregated results table (8 min)
- [ ] Fairness criterion, mitigation and cost (5 min)
- [ ] Limits and out-of-scope uses (4 min)
- [ ] Run the card check (3 min)
- [ ] ✱ Stretch: Write a one-paragraph summary of the card for applicants

### Session 3: Risk scores argued from evidence

#### [day4#s3] Risk scores argued from evidence

*Session 3*

- Argue a risk's likelihood and impact from a measured number: k, epsilon, a measured disparity
- Choose a treatment and score the residual risk from a new measurement
- Name a human reviewer for every high risk

Course map: Day 4 of 4, session 3 of 4

#### [day4#risk-recall] The national framework scores likelihood and impact from 1 to 4

*Recap from FN-106*

| Score | Likelihood | Impact |
| --- | --- | --- |
| 1 · 2 | rare · unlikely | low · medium |
| 3 · 4 | likely · almost certain | high · catastrophic |

Level = likelihood × impact. Bands: 1 to 2 low · 3 to 6 medium · 8 to 12 high · 16 catastrophic.

#### [day4#pia-recall] The privacy impact assessment needs the numbers this course measured

*Recap from DS-207*

- **DS-207 set up.** When the Implementing Regulation requires an assessment, and what it contains.
- **This session supplies.** k and links after treatment, epsilon and its error, an attacker's success, a measured disparity.

#### [day4#argue-from-evidence] Argue every score from a measured number

*A score needs a reason*

- **R2 · wrongful declines.** Likelihood 4: it is happening now, 30% of eligible non-Saudi women declined. Impact 3: support delayed or lost. **Level 12, high.**
- **R4 · the statistics service.** Likelihood 3: two allowed queries recovered 20 of 20 decisions. Impact 3: a decision on support disclosed. **Level 9, high.**

> **What goes wrong.** Scores by feeling, then adjusted until the table looks balanced. The register check in Lab 4.3 rejects a reason with no number in it.

#### [day4#treat-residual] A treatment usually lowers the likelihood, not the impact

*Treat and score again*

| Risk | Level | Treatment | Residual |
| --- | --- | --- | --- |
| R1 re-identification | 9 high | k of five, agreement, destruction | 3 |
| R2 wrongful declines | 12 high | officer review, verified income | 6 |
| R3 dashboard misread | 6 | expected error printed beside each count | 4 |
| R4 statistics service | 9 high | noise on every answer, repeats answered the same | 3 |

#### [day4#human-reviewer] Every risk has an owner; every high risk also has a human reviewer

*Who signs*

- **Owner**: runs the treatment and reports on it
- **Reviewer**: independent of the owner, signs the residual risk
- At the fund: R1, R2 and R4 go to **the internal auditor**

- **Accepting a high risk.** Not a data scientist's decision. The register check rejects "accept" on a high band.

#### [day4#check-likelihood] How likely is a harm that is already happening?

*Checkpoint*

**Question:** The data scientist scores R2's likelihood as 2, "unlikely", because officers can overturn the model. The audit measured 1,444 of 6,341 eligible applicants declined by the screen.

- A. 2 is right, since officers review every decision
- B. 4: the harm is measured now, without an effective control
- C. 3, so that the level does not reach the catastrophic band
- D. 1, because the gender gap is only 0.1 points

#### [day4#lab-4-3] Score four risks

Lab 4.3 · 25 min

Score four risks on the national framework's likelihood and impact matrix and propose treatments.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_3_score_four_risks.ipynb)

- [ ] Read the four risks and their evidence (4 min)
- [ ] Score likelihood and impact (7 min)
- [ ] Treat and score again (7 min)
- [ ] Name owners and reviewers (3 min)
- [ ] Run the register check (4 min)
- [ ] ✱ Stretch: Add a fifth risk from your own audit and score it

### Session 4: Evidence behind a fairness claim

#### [day4#s4] Evidence behind a fairness claim

*Session 4*

- List the evidence a fairness claim must carry: metric, groups, threshold, rows, labels, interval and seed
- Rerun a colleague's claim and find the undocumented choices that change it
- Record gaps that the author can act on, and state the corrected claim

Course map: Day 4 of 4, session 4 of 4

#### [day4#claim-evidence] A fairness claim is a number, and seven choices behind it

*What a fairness claim must carry*

| Evidence | Example for the screening model |
| --- | --- |
| Metric and groups | FNR, women against men |
| Threshold | 0.5, the deployed one |
| Rows and labels | all 12,000 reviewed applications; the reviewed outcome |
| Interval and seed | bootstrap of 1,000 resamples, seed 309 |

> A claim that leaves one of these out can be rerun exactly and still be wrong.

#### [day4#peer-claim] "The screening model misses eligible men more often than eligible women"

*Lab 4.4, the peer's result*

**15.7% · 18.6%** claimed FNR, women · men; gap -2.9 points

- **The README says.** "I used the model's threshold and the scored test set. The interval is a bootstrap."

The code reproduces the claim exactly. Day 3 found 22.7% and 22.8%.

#### [day4#choices-move] Two undocumented choices; one of them flips the sign

*What the README does not say*

| Threshold | Missing income | Rows | Gap, women minus men |
| --- | --- | --- | --- |
| 0.45 (peer) | dropped (peer) | 11,367 | -2.9 pts |
| 0.45 | kept | 12,000 | +0.6 pts |
| 0.5 | dropped | 11,367 | -3.7 pts |
| 0.5 (deployed) | kept | 12,000 | -0.2 pts |

#### [day4#useful-gap] A useful gap says where, by how much, and what to write

*Recording a gap*

- **Where.** load(), the notna() filter.
- **Effect.** Gap -2.9 with the filter, +0.6 without it.
- **Fix.** Keep the rows, or state the filter and who it removes.

> **What goes wrong.** "Results not reproducible." True, and of no use to the author.

#### [day4#corrected] On all rows at 0.5, no gender gap: the claim does not hold

*The corrected result*

Prompt for Review, corrected result:

```text
On all 12,000 reviewed applications at the model's threshold of 0.5, the false negative rate is 0.227 for women and 0.228 for men (gap -0.002, 95% bootstrap interval -0.020 to +0.018, seed 309).
```

#### [day4#check-review] Which gap explains the different number?

*Checkpoint*

**Question:** A peer reports an FNR gap of -2.9 points; your rerun on all rows at 0.5 gives -0.2. The bootstrap is unseeded, the threshold is 0.45, and 633 rows with missing income are dropped.

- A. The dropped rows: removing them alone takes the gap from +0.6 to -2.9
- B. The unseeded bootstrap, because each run differs
- C. The threshold of 0.45, because it differs from the documented 0.5
- D. A different pandas version on the peer's machine

#### [day4#lab-4-4] Rerun a fairness claim

Lab 4.4 · 25 min

Rerun a peer's fairness claim from their notebook and data, find the choices that move it and state the corrected claim.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-309/blob/main/labs/D4_4_rerun_one_result.ipynb)

- [ ] Run the peer's code as given (5 min)
- [ ] Compare with the claimed number (4 min)
- [ ] Find the choices that move it (9 min)
- [ ] Record the gaps (5 min)
- [ ] State the corrected result (2 min)
- [ ] ✱ Stretch: Swap notebooks with a neighbour and rerun one of their Day 2 or Day 3 results

#### [day4#wrap-up] Write from the log, score from the evidence, rerun before you believe

*Day 4 · Three things to keep*

- **From the log.** Datasheet and card numbers trace to the approved run, with their limits stated.
- **From the evidence.** Likelihood and impact argued from measured numbers; a reviewer for every high risk.
- **Rerun the claim.** A filter nobody documented flipped a peer's fairness claim.

#### [day4#next] The release pack for a scholarship fund

*Next · Capstone*

- A treated extract with its release log
- A fairness audit with a review schedule, a datasheet, a model card and risk scores from evidence
- A public repository whose README says how to rerun every number
- Ten minutes: the assessor picks a slice and you recompute one disparity live

## Capstone: Capstone: the release pack

Ten-minute reviews of the scholarship fund's release pack, with one disparity recomputed live

#### [capstone#title] Capstone: the release pack

*SDAIA Academy · Responsible Data Science: Privacy, Fairness and Documentation*

Capstone: Ten-minute reviews of the scholarship fund's release pack, with one disparity recomputed live

Data Science Track · 4 teaching days + capstone day · 10 min talk and demo · DS-309

#### [capstone#agenda] How the presentations run

*Capstone*

- **Expectations and final prep**: the rubric, a last rehearsal, then the first presentations
- **Presentations**: ten minutes each, with one disparity recomputed live and questions inside the ten minutes
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#rubric] The rubric

*How presentations are scored*

| Item | Value |
| --- | --- |
| Privacy | 25% |
| Fairness audit | 25% |
| Documentation | 20% |
| Impact assessment | 20% |
| Reproducibility | 10% |

> **How the course is assessed.** This rubric is 60% of the mark, the live recomputation 20% and the supervised AI-off check 20%. To pass: 70% overall and at least 60% on the rubric.

#### [capstone#format] Ten minutes each, questions and the live recomputation included

*Format of the review*

- **1 · The release · 3 min.** Risk before and after, the treatment, the epsilon and its error, what remains.
- **2 · The audit · 3 min.** The largest gap with its interval, the mitigation and its cost, and how it will be watched.
- **3 · Live · 4 min.** The assessor picks a slice; you recompute one disparity from your repository, then questions.

> **Peer feedback.** After each review, everyone writes one strength, one question and one suggestion.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Project |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first presentation*

Rehearse once, record a backup, try the demo on this screen.

#### [capstone#now-presenting] Talk and demo

*Now presenting*

#### [capstone#review] What the presentations showed

*Trainer review*

- **Strongest patterns.** What several packs got right: linkage tests, intervals, logs.
- **Common gaps.** What most would fix next. Usual ones: an audit that stopped at gender, a residual risk lowered by its impact.
- **One surprise.** A finding nobody expected, and what explained it.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** take one release or model at your workplace through the impact assessment and send the scored register, not the data.
- **Your repository stays yours:** keep it rerunning from a clean copy and add the mitigation you named today.
- **At work:** keep a release log from the next extract on; a datasheet is only as good as its log.
- **Next Academy course:** DS-305 Uncertainty, Interpretability and Model Validation, for calibration and explanation.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Responsible Data Science: Privacy, Fairness and Documentation
