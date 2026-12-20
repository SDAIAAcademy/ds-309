---
course: "Responsible Data Science: Privacy, Fairness and Documentation"
code: "DS-309"
version: "2027.5.0"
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

- **Day 1 · Find.** What points at a person, and how easily a file without names gives someone away.
- **Day 2 · Reduce.** Coarser records, noisy counts, masked test copies, each with its cost.
- **Day 3 · Audit.** Whether a model fails some groups more often, and how to keep checking.
- **Day 4 · Document.** What others need to use, judge and rerun the work.

> **Day 5 · Capstone.** A release pack for a second case, a scholarship model, reviewed for ten minutes with one result recomputed live.

#### [day1#how-this-course-works] Every claim about risk or fairness ends in a measured number

*How this course works*

- **Measure, then decide.** A control without a measurement is a hope.
- **Reference states.** Every lab starts from supplied files, and every exercise has a safety net.
- **Synthetic data only.** 60,000 invented applicants. Identifiers carry the marker `SYN`. No lab calls or downloads a model.

> **AI policy.** AI off for the supervised check and for Lab 1.1. In the other labs an assistant may explain a method or an error, but it does not produce the audit. In the capstone anything goes, and you defend it live.

#### [day1#the-case] A housing support fund and its screening model

*One case all week*

A fictional public fund that screens applications for housing support (the case organisation). Its **eligibility screening model** (نموذج فرز الاستحقاق) scores each application before an officer decides.

- **A researcher's request.** A university researcher asks for row-level data on household size, income and approval.
- **Publications and a test copy.** District counts for a public dashboard, and a test copy for the developers of a new case system.
- **An audit.** Internal audit asks whether the model misses eligible applicants more often in some groups.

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
- **Session 2 · Release controls: guarantee and cost**: Five release controls compared by what each guarantees, what it costs the analysis and what it needs around it
- **Session 3 · Linkage attacks**: How a release with no names is joined to an outside file, and what a link discloses
- **Session 4 · Measuring disclosure risk**: Equivalence classes, uniqueness and k, and why k alone misses what a group reveals

#### [day1#course-map] The course at a glance

*Responsible Data Science: Privacy, Fairness and Documentation*

### Session 1: Finding personal data, including the fund's own formats

#### [day1#s1] Finding personal data, including the fund's own formats

*Session 1*

- Tell direct identifiers, quasi-identifiers and sensitive attributes apart in a real table
- Write detection rules for the fund's own identifier formats in fields and free text
- Measure a detector's recall and precision on a labelled sample before trusting it

Course map: Day 1 of 4, session 1 of 4

#### [day1#pdpl-recap] What this course assumes

*Before we start*

- Personal data is any data that could lead to identifying a person, directly or indirectly.
- It is used for the purpose it was collected for. Another use is allowed only in cases the law lists. Either way, use only the fields needed.
- Pseudonymised data carries a code in place of names. It is still personal data.
- A rule's recall is the share of the true cases it finds; its precision is the share of its hits that are right.

More depth: DS-207 and AE-201.

#### [day1#three-kinds-of-field] What could a stranger do with each group of columns?

*Not every field identifies the same way*

| In the fund's table | What it does | Kind |
| --- | --- | --- |
| national identifier, name, mobile, e-mail, applicant number | points at one person by itself | Direct identifier |
| birth date, gender, postcode, district, nationality, household size | points at one person in combination, and someone outside could know it | Quasi-identifier |
| income, social security, disability in the household, the fund's decision | what an attacker wants to learn | Sensitive attribute |
| the officers' case notes | can hold any of the above | Free text |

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

**2,470** of 60,000 notes hold a mobile, a national identifier or a first name

> **What goes wrong.** A pipeline drops the identifier columns and keeps the note "for context". The extract now carries names and numbers in free text.

#### [day1#fund-formats] No off-the-shelf detector knows the fund's own numbers

*Formats only the fund knows*

| Format | Example | Personal data? |
| --- | --- | --- |
| Applicant number | `YH-029234`, also typed `YH029234` | yes: it opens one person's file |
| Case reference | `YC-2025-057777-0`; the last is a check digit, computed from the others to catch typing errors | yes: one person's case |
| Payment batch | `YC-2024-688386` | no: one number for hundreds of applicants |
| Voucher | `YC-2024-123456-7` | no, though it has the shape of a case reference |
| Form code | `YH-F12` | no: a form, not a person |

> **Start from the fund's own register of formats**, not from a library's defaults.

#### [day1#rule-shape-and-check] A detection rule has three parts, and each one can be measured

*Detection rules*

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

#### [day1#release-recall] The rules say whether data may leave, not in what form

*Before a release*

- **How sensitive is it?** The level follows the impact of disclosure: the fund's table is Restricted. Removing names does not lower it while people can still be singled out.
- **What is it for?** A legitimate purpose, the minimum necessary, and a request approved by the researcher's institution.

> **In what form** is the job of a release control: a treatment applied before data leaves, with a guarantee and a cost.

#### [day1#five-controls] Five controls, each with a different guarantee

*The controls a release can use*

| Control | What it guarantees | What defeats it |
| --- | --- | --- |
| Pseudonymisation | a code in place of direct identifiers | the key, or the quasi-identifiers left beside the code |
| De-identification | each record looks like several others on the chosen fields | look-alikes that share a secret; fields nobody chose |
| Aggregation | counts, not rows; counts under a minimum are left out (suppression) | two tables that differ by a few people |
| Differential privacy | noise on each answer limits what any one person changes | more releases, each spending more |
| Format-preserving masking | look-alike identifiers that keep format and joins | the key; rare combinations of other fields |

#### [day1#measured-cost] Each control costs the analysis something you can measure

*Price a control on your own data*

| Control | Measured cost on the fund's data |
| --- | --- |
| De-identification | coarser birth dates and places, 0.49% of records suppressed |
| Aggregation with a minimum of 10, district by gender by nationality | 43 of 235 cells, 184 approved applicants |
| Differential privacy at epsilon 0.5 (the noise setting: smaller means more noise) | a mean error of 1.92 applicants per district |
| Format-preserving masking | none to the test system; a key to guard |

#### [day1#cost-lands-on-small-groups] Who disappears when small counts are suppressed?

*A minimum of 10 per count*

Approved applicants by district, gender and nationality: under 1% of them disappear.

- **0%** of approved Saudi applicants lost
- **6.7%** of approved non-Saudi women lost
- **12.5%** of approved non-Saudi men lost

> The cost lands on the smallest groups: the ones a fairness audit most needs.

#### [day1#five-safes] Beyond the treated data, what else must hold for the university study?

*Safeguards around a release*

| Safe | For the university study |
| --- | --- |
| Data | de-identified, with the risk left measured |
| Projects | a stated research purpose, approved by the institution |
| People | named researchers bound by an agreement that forbids linking |
| Settings | where the data is used: the university's server, or the fund's own |
| Outputs | tables checked for small cells before publication |

Together they are the Five Safes: a strong one can offset a weak one.

#### [day1#match-control] The use decides the control, and every control leaves some risk

*Fit the control to the release*

| Use | Control | Risk that remains |
| --- | --- | --- |
| Follow one applicant over years inside the fund | pseudonymisation | whoever holds the key can undo it |
| Regional counts, published once a year | aggregation | this year's table minus last year's |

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

> **In our case.** A synthetic volunteers register published online: 9,000 people, 3,000 of whom applied to the fund.

#### [day1#linkage-result] How many of the register's 3,000 applicants can be named?

*Birth date, gender and postcode*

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

- Finding a person's row is identity disclosure
- Learning a sensitive value about them is attribute disclosure

#### [day1#coarser-join] What if the release held the birth year instead of the birth date?

*The same attack, one field changed*

| Join on | Claimed | Correct | Success | Precision |
| --- | --- | --- | --- | --- |
| birth date, gender, postcode | 3,042 | 2,976 | 99.2% | 97.8% |
| birth year, gender, postcode | 1,595 | 506 | 16.9% | 31.7% |

> **Takeaway.** Not zero, but two in three claimed links are now wrong: the attacker can no longer tell which ones to trust.

#### [day1#background-knowledge] Assume the attacker knows someone who applied

*Who the attacker is*

- **Journalist.** Has an outside file and links whoever links; does not know who applied.
- **Prosecutor.** Knows a specific person is in the release and looks for their row.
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

#### [day1#equivalence-class] How many people does a record hide among?

*Risk without an outside file*

| age band | gender | region | nationality | people like this |
| --- | --- | --- | --- | --- |
| 31-40 | F | Region R12 | Saudi | 1,410 |
| 41-50 | M | Region R13 | Saudi | 409 |
| 51-60 | F | Region R02 | Non-Saudi | 1 |

- Everyone who looks the same on the quasi-identifiers forms an equivalence class; a class of 1 is a **unique** record
- The size of the smallest class is the release's **k**. Setting a minimum for it is k-anonymity

#### [day1#three-releases-risk] How exposed are the same 60,000 people in each release?

*Three candidates for the study*

Average risk: the mean chance of picking the right record.

| Release | Quasi-identifiers | Unique | In classes below 5 | Average risk |
| --- | --- | --- | --- | --- |
| A | birth date, gender, postcode | 59,458 | 100% | 0.996 |
| B | birth year, gender, district, nationality | 2,152 | 14.3% | 0.129 |
| C | age band, gender, region, nationality | 7 | 0.1% | 0.004 |

All three have k = 1.

#### [day1#k-is-a-floor] k is a floor for the most exposed person, not an average

*What k tells you*

- **k = 5**: every record hides among at least five; one unique record makes k = 1 for the whole release
- The fund's target: **k of at least 5**
- Report k with the **share below the target** and the **average risk**

- **Average risk.** Each record's risk is one over its class size. Release C averages 0.004; its highest is still 1.

#### [day1#attribute-disclosure] k is met. What can still go wrong for him?

*A neighbour in a class of five*

- **Homogeneity.** All five are on social security: the class shares one value, so k is met and the value is disclosed anyway. In release B, 661 of 3,241 classes of five or more share one value: "no".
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

- **ARX.** A desktop and Java tool that searches for treatments and measures risk.
- **sdcMicro.** An R package for statistical disclosure control.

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

- Treat release A to k of at least five and measure the loss
- Publish district counts with differential privacy
- Attack the fund's statistics service, then defend it
- Mask a test copy and check what leaves the fund
- Before tomorrow: rerun Lab 1.4 if it did not finish
