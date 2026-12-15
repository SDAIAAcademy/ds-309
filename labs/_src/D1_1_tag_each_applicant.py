# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.1 · Tag the fields and detect the fund's formats (AI-off)
#
# Day 1 · Session 1 (Finding personal data, including the fund's own formats) · 25 min.
#
# A public housing support fund (the case organisation) holds 60,000 applications in one table. Before
# anything leaves the fund you need to know where the personal data is: in which fields, and in which
# free text. Generic patterns find mobiles and national identifiers; nothing off the shelf knows the
# fund's own applicant numbers and case references. You tag every field, find the generic identifiers
# in the case notes, then write detection rules for the fund's own formats and measure them on notes
# an officer labelled.
# **AI off**: this lab is done without an assistant, as the supervised check will be.
#
# **Reference state.** `data/applicants.csv.gz` and `data/case_notes_labelled.csv`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Load the table and list its fields (3')
# - [ ] 2 · Tag each field by identifiability (6')
# - [ ] 3 · Find generic identifiers in the case notes (4')
# - [ ] 4 · Write detection rules for the fund's own formats (7')
# - [ ] 5 · Measure recall and precision on the labelled sample (5')
# - [ ] ✱ Stretch · Send shape-only matches to a person instead of dropping them, and count the notes a person would read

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

import re
import pandas as pd
import fund as U

# %% [markdown]
# ## 1 · Load the table and list its fields (3')
#
# Look at three rows and at the list of columns. Every value is synthetic: identifiers carry the
# marker `SYN`, and e-mail addresses end in `example.org`.

# %%
apps = U.load("applicants.csv.gz")
print(len(apps), "applications,", apps.shape[1], "fields")
print(apps.head(3).T)

# %% [markdown]
# ## 2 · Tag each field by identifiability (6')
#
# Four tags, and a fifth for text:
#
# | Tag | Meaning | Test |
# |---|---|---|
# | `direct` | identifies one person by itself | could you phone or find the person with this field alone? |
# | `quasi` | identifies in combination, and someone outside could know it | would a neighbour, an employer or a public list hold it? |
# | `sensitive` | what an attacker wants to learn about a person | would disclosure harm the person or expose their finances, health or support? |
# | `other` | none of these | |
# | `free_text` | free text, which can hold any of the above | |
#
# ✏️ **Exercise** · Complete `make_tags()`: one tag for every field.

# %%
def make_tags() -> dict:
    # BEGIN SOLUTION
    return {
    "applicant_id": "direct", "national_id": "direct", "full_name": "direct", "mobile": "direct", "email": "direct",
    "birth_date": "quasi", "gender": "quasi", "nationality": "quasi", "marital_status": "quasi", "region": "quasi",
    "district": "quasi", "postcode": "quasi", "household_size": "quasi", "employment": "quasi",
    "monthly_income_sar": "sensitive", "disability_in_household": "sensitive", "social_security": "sensitive",
    "tenure": "other", "monthly_rent_sar": "other", "application_date": "quasi", "office": "quasi",
    "officer_decision": "sensitive", "case_note": "free_text",
    }
    # END SOLUTION

# %%
# Check, with a safety net: the cells below still run when the exercise is not done yet
try:
    tags = make_tags()
except NotImplementedError:
    tags = U.reference("lab11_tags")
U.keep("lab11_tags", tags)
U.check(set(tags) == set(apps.columns), "every field has a tag")
key_direct = {"applicant_id", "national_id", "full_name", "mobile", "email"}
U.check({f for f, t in tags.items() if t == "direct"} == key_direct, "the five direct identifiers are tagged direct")
print(pd.Series(tags).value_counts())

# %% [markdown]
# **Look at** `applicant_id`. It is the fund's own number, not a name. Why is it a direct
# identifier inside the fund? Because anyone with the fund's systems can look the person up with
# it alone. Outside the fund it is a key to the person's whole file.

# %% [markdown]
# ## 3 · Find generic identifiers in the case notes (4')
#
# Officers type notes. Some contain a mobile number, a national identifier or a first name.
#
# ✏️ **Exercise** · Write `identifiers_in(note)`: return the set of kinds found (`"mobile"`,
# `"national_id"`, `"name"`). Mobiles look like `05-SYN-123456`, national identifiers like
# `SYN1234567`. For names, use the first names that appear in `full_name`.

# %%
FIRST_NAMES = set(apps["full_name"].str.split().str[0])

def identifiers_in(note) -> set:
    # BEGIN SOLUTION
    found = set()
    if not isinstance(note, str) or not note:
        return found
    if re.search(r"05-SYN-\d{6}", note):
        found.add("mobile")
    if re.search(r"\bSYN\d{7}\b", note):
        found.add("national_id")
    if any(w.strip(".,;") in FIRST_NAMES for w in note.split()):
        found.add("name")
    return found
    # END SOLUTION

# %%
try:
    hits = apps["case_note"].map(identifiers_in)
    n_hits = int((hits.map(len) > 0).sum())
    kinds = pd.Series([k for s in hits for k in s]).value_counts().to_dict()
except NotImplementedError:
    ref = U.reference("lab11_notes")
    n_hits, kinds = ref["n_hits"], ref["kinds"]
U.keep("lab11_notes", {"n_hits": n_hits, "kinds": kinds})
print(n_hits, "notes hold an identifier:", kinds)
U.check(n_hits == U.json("reference/generator_facts.json")["notes_with_identifiers"],
        "every planted identifier in the notes is found, and nothing else")

# %% [markdown]
# **Recall from DS-207.** Which of these fields may leave, and in what form, is a minimisation decision
# taken against the purpose; a pseudonymised extract is still personal data. This lab does the step
# before: finding everything that identifies.

# %% [markdown]
# ## 4 · Write detection rules for the fund's own formats (7')
#
# The fund writes two identifiers of its own into notes, and no generic detector knows them:
#
# | Format | Shape | Rule of the format |
# |---|---|---|
# | Applicant number | `YH-` and six digits, e.g. `YH-029234` | officers sometimes drop the hyphen: `YH029234` |
# | Case reference | `YC-` year `-` six digits `-` one check digit, e.g. `YC-2025-057777-0` | the last digit is a Luhn check digit over the ten digits before it |
#
# Two look-alikes are **not** personal data: payment batch numbers (`YC-2024-688386`, one number for
# hundreds of applicants) and voucher numbers (`YC-2024-123456-7`, the same shape as a case reference,
# but the last digit is not a check digit). An officer labelled 1,500 notes for both formats.
#
# ✏️ **Exercise** · Write `luhn_ok(digits)` and two detectors: `applicant_number_in(note)` and
# `case_reference_in(note, validate)`. With `validate=False` the case rule checks the shape only; with
# `validate=True` it also requires a valid check digit.

# %%
labelled = U.load("case_notes_labelled.csv")
print(len(labelled), "labelled notes;", labelled[["has_applicant_number", "has_case_reference"]].sum().to_dict())
print(labelled["case_note"].head(6).to_string())

CASE_SHAPE = re.compile(r"\bYC-(\d{4})-(\d{6})-(\d)\b")

def luhn_ok(digits: str) -> bool:
    # BEGIN SOLUTION
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0
    # END SOLUTION

def applicant_number_in(note: str) -> bool:
    # BEGIN SOLUTION
    return bool(re.search(r"\bYH-?\d{6}\b", note))
    # END SOLUTION

def case_reference_in(note: str, validate: bool) -> bool:
    # BEGIN SOLUTION
    found = CASE_SHAPE.findall(note)
    if not validate:
        return bool(found)
    return any(luhn_ok(year + serial + check) for year, serial, check in found)
    # END SOLUTION

# %%
try:
    U.check(luhn_ok("2025057777" + "0") and not luhn_ok("2025057777" + "1"), "the check digit of YC-2025-057777-0 is 0")
    pred = pd.DataFrame({
        "applicant": labelled["case_note"].map(applicant_number_in),
        "case_shape": labelled["case_note"].map(lambda n: case_reference_in(n, validate=False)),
        "case_valid": labelled["case_note"].map(lambda n: case_reference_in(n, validate=True)),
    })
except NotImplementedError:
    pred = pd.DataFrame(U.reference("lab11_pred"))
U.keep("lab11_pred", pred.astype(int).to_dict(orient="list"))
pred = pred.astype(bool)
print(pred.sum().to_dict())

# %% [markdown]
# ## 5 · Measure recall and precision on the labelled sample (5')
#
# **Recall** is the share of notes that hold the identifier which the rule finds; **precision** is
# the share of the rule's hits that really hold it. A detector you have not measured is a guess.
#
# ✏️ **Exercise** · Write `measure(found, truth)`: true positives, false positives, false negatives,
# recall and precision.

# %%
def measure(found: pd.Series, truth: pd.Series) -> dict:
    # BEGIN SOLUTION
    found, truth = found.astype(bool), truth.astype(bool)
    tp, fp, fn = int((found & truth).sum()), int((found & ~truth).sum()), int((~found & truth).sum())
    return {"tp": tp, "fp": fp, "fn": fn, "recall": round(tp / (tp + fn), 3), "precision": round(tp / (tp + fp), 3)}
    # END SOLUTION

# %%
strict = labelled["case_note"].str.contains(r"\bYH-\d{6}\b")
try:
    scores = {
        "applicant number, hyphen required": measure(strict, labelled["has_applicant_number"]),
        "applicant number, hyphen optional": measure(pred["applicant"], labelled["has_applicant_number"]),
        "case reference, shape only": measure(pred["case_shape"], labelled["has_case_reference"]),
        "case reference, shape and check digit": measure(pred["case_valid"], labelled["has_case_reference"]),
    }
except NotImplementedError:
    scores = U.reference("lab11_scores")
U.keep("lab11_scores", scores)
print(pd.DataFrame(scores).T.to_string())
U.check(scores["applicant number, hyphen optional"]["recall"] == 1.0, "the applicant rule finds every labelled applicant number")
U.check(scores["case reference, shape only"]["precision"] < scores["case reference, shape and check digit"]["precision"],
        "the check digit raises precision")
U.check(scores["case reference, shape only"]["recall"] > scores["case reference, shape and check digit"]["recall"],
        "and costs recall: mistyped references fail the check")
pd.DataFrame(scores).T.to_csv(U.out("lab11") / "detector_scores.csv")

# %% [markdown]
# **Look at** the two case rules. The shape rule finds every case reference and flags vouchers too; the
# check digit removes most vouchers and misses the references an officer mistyped. Which you use
# depends on where the output goes: before data leaves the fund a miss is a leak, so recall comes
# first, and a person reads what only the shape matched.

# %% [markdown]
# ## ✱ Stretch · Send shape-only matches to a person
#
# Count the notes that match the shape but fail the check digit. That is the reading load of a rule
# that redacts validated references and sends the rest to a person.

# %%
review = pred["case_shape"] & ~pred["case_valid"]
print(int(review.sum()), "notes for a person to read, of", len(labelled))

# %% [markdown]
# ## Check yourself
#
# 1. Why is `postcode` a quasi-identifier and not a direct one?
# 2. A note says "Spoke to Fulana at the branch". Which tag does the whole field get, and why?
# 3. A detector finds 292 of 309 case references and 15 of its 307 hits are vouchers. What are its recall and precision?
#
# <details><summary>Answers</summary>
#
# 1. A postcode alone covers many people; with a birth date and a gender it points at one.
# 2. `free_text`: any note may hold identifiers, so the field is treated as identifying and dropped or redacted as a whole.
# 3. Recall 292 / 309 = 94.5%; precision (307 − 15) / 307 = 95.1%.
# </details>
#
# **Carry forward.** `artifacts/lab11/detector_scores.csv` is the LO1 evidence for your portfolio; Lab 2.4
# reuses the rules in an output filter.
