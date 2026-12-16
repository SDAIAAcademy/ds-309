---
course: "Responsible Data Science: Privacy, Fairness and Documentation"
code: "DS-309"
version: "2027.3.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-309/slides/day1.html"
---

# Responsible Data Science: Privacy, Fairness and Documentation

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
