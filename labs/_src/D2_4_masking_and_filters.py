# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.4 · A masked test copy and an output filter
#
# Day 2 · Session 4 (Format-preserving masking and output filters) · 25 min.
#
# The developers of the new case system of a public housing support fund (the case organisation) ask
# for "a copy of the applicant table to test with". Their system validates every identifier and joins
# applicants to payments, so random strings will not do. You mask the identifiers with a keyed,
# deterministic, format-preserving replacement, prove that the validators pass, the joins hold and no
# original value remains, then measure the output filter that checks everything leaving the fund, on
# 300 draft outputs seeded with personal data.
#
# **Reference state.** `data/applicants.csv.gz`, `data/payments.csv` and `data/draft_outputs.csv`.
# Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the developers' request and the validators (3')
# - [ ] 2 · Write keyed, format-preserving replacements for three identifiers (7')
# - [ ] 3 · Mask the table and run the validators and the join test (5')
# - [ ] 4 · Run the output filter on the seeded outputs and measure it (6')
# - [ ] 5 · Choose block or redact for each kind of output (4')
# - [ ] ✱ Stretch · Find the rare records that stay recognisable after masking and decide what else the test copy needs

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

import hashlib, hmac, re
import pandas as pd
import fund as U

# %% [markdown]
# ## 1 · Read the developers' request and the validators (3')
#
# The case system rejects any record whose identifiers fail these checks. The case reference's last
# digit is a Luhn check digit (Lab 1.1). All formats are the fictional fund's own.

# %%
apps = U.load("applicants.csv.gz")
payments = U.load("payments.csv")

def luhn_digit(digits: str) -> int:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 0:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return (10 - total % 10) % 10

VALID = {
    "applicant_id": lambda v: bool(re.fullmatch(r"YH-\d{6}", v)),
    "national_id": lambda v: bool(re.fullmatch(r"SYN\d{7}", v)),
    "case_reference": lambda v: bool(re.fullmatch(r"YC-\d{4}-\d{6}-\d", v)) and luhn_digit(v[3:7] + v[8:14]) == int(v[-1]),
}
print({f: bool(apps[f].map(VALID[f]).all()) for f in ("applicant_id", "national_id")},
      "| payments:", bool(payments["case_reference"].map(VALID["case_reference"]).all()))
print(len(payments), "payments join", payments["applicant_id"].isin(apps["applicant_id"]).sum(), "applicants")

# %% [markdown]
# ## 2 · Write keyed, format-preserving replacements for three identifiers (7')
#
# `fpe(digits, key)` below permutes a string of digits under a secret key: the same input and key
# always give the same output (so joins hold), two inputs never give the same output (so nothing
# collides), and the length stays the same (so formats hold). It is a ten-round Feistel network, the
# construction behind NIST's FF1. **For teaching only**: in production use a vetted FF1 library.
#
# ✏️ **Exercise** · Write the three replacements:
# - `mask_applicant(v)`: `YH-` then `9` then `fpe` of the last five digits. Real numbers start with `0`,
#   so masked ones sit in a range no real applicant uses.
# - `mask_case(v)`: keep the year, mask the six-digit serial exactly as the applicant number (the
#   serial *is* the applicant's), and recompute the check digit.
# - `mask_national(v)`: `SYN` then `fpe` of the seven digits.

# %%
KEY = b"test-copy-key-held-by-the-data-protection-officer"  # in real use: from a key store, never in code

def _round(key: bytes, i: int, half: str, m: int) -> int:
    mac = hmac.new(key, f"{i}|{half}".encode(), hashlib.sha256).digest()
    return int.from_bytes(mac[:8], "big") % (10 ** m)

def fpe(digits: str, key: bytes = KEY, decrypt: bool = False) -> str:
    n = len(digits); u = n // 2; v = n - u
    a, b = digits[:u], digits[u:]
    rounds = range(9, -1, -1) if decrypt else range(10)
    for i in rounds:
        m = u if i % 2 == 0 else v
        if not decrypt:
            c = (int(a) + _round(key, i, b, m)) % 10 ** m
            a, b = b, str(c).zfill(m)
        else:
            c = (int(b) - _round(key, i, a, m)) % 10 ** m
            a, b = str(c).zfill(m), a
    return a + b

def mask_applicant(v: str) -> str:
    # BEGIN SOLUTION
    return "YH-9" + fpe(v[4:])
    # END SOLUTION

def mask_case(v: str) -> str:
    # BEGIN SOLUTION
    year, serial = v[3:7], "9" + fpe(v[9:14])
    return f"YC-{year}-{serial}-{luhn_digit(year + serial)}"
    # END SOLUTION

def mask_national(v: str) -> str:
    # BEGIN SOLUTION
    return "SYN" + fpe(v[3:])
    # END SOLUTION

# %%
sample = apps.iloc[0]
try:
    shown = {"applicant_id": (sample["applicant_id"], mask_applicant(sample["applicant_id"])),
             "national_id": (sample["national_id"], mask_national(sample["national_id"])),
             "case_reference": (payments.iloc[0]["case_reference"], mask_case(payments.iloc[0]["case_reference"]))}
    masker = {"applicant_id": mask_applicant, "national_id": mask_national, "case_reference": mask_case}
except NotImplementedError:
    shown = U.reference("lab24_shown")
    masker = {"applicant_id": lambda v: "YH-9" + fpe(v[4:]), "national_id": lambda v: "SYN" + fpe(v[3:]),
              "case_reference": lambda v: f"YC-{v[3:7]}-9{fpe(v[9:14])}-{luhn_digit(v[3:7] + '9' + fpe(v[9:14]))}"}
U.keep("lab24_shown", shown)
for k, (a, b) in shown.items():
    print(f"{k:15} {a:>18} -> {b}")
U.check(fpe(fpe("12345"), decrypt=True) == "12345", "the key reverses the masking: the copy is still personal data")

# %% [markdown]
# ## 3 · Mask the table and run the validators and the join test (5')

# %%
test_apps = apps.copy()
test_pay = payments.copy()
for f in ("applicant_id", "national_id"):
    test_apps[f] = apps[f].map(masker[f])
test_pay["applicant_id"] = payments["applicant_id"].map(masker["applicant_id"])
test_pay["case_reference"] = payments["case_reference"].map(masker["case_reference"])
test_apps["full_name"] = "Test applicant " + test_apps["applicant_id"].str[3:]
test_apps["mobile"] = "05-SYN-" + apps["mobile"].str[-6:].map(fpe)
test_apps["email"] = "applicant" + test_apps["applicant_id"].str[3:] + "@example.org"
test_apps["case_note"] = ""  # free text is not masked: it is dropped

result = {
    "validators_pass": {f: bool(test_apps[f].map(VALID[f]).all()) for f in ("applicant_id", "national_id")}
    | {"case_reference": bool(test_pay["case_reference"].map(VALID["case_reference"]).all())},
    "payments_joined": int(test_pay["applicant_id"].isin(test_apps["applicant_id"]).sum()),
    "case_serial_matches_applicant": bool((test_pay["case_reference"].str[8:14] == test_pay["applicant_id"].str[3:]).all()),
    "distinct_values_kept": bool(test_apps["applicant_id"].nunique() == apps["applicant_id"].nunique()
                                 and test_apps["national_id"].nunique() == apps["national_id"].nunique()),
    "applicant_ids_left": int(test_apps["applicant_id"].isin(apps["applicant_id"]).sum()),
    "national_ids_equal_to_a_real_one": int(test_apps["national_id"].isin(apps["national_id"]).sum()),
}
U.keep("lab24_result", result)
print(pd.Series(result).to_string())
U.check(all(result["validators_pass"].values()), "every masked identifier passes the case system's validators")
U.check(result["payments_joined"] == len(payments), "every payment still joins to its applicant")
U.check(result["distinct_values_kept"], "no two identifiers were masked to the same value")
U.check(result["applicant_ids_left"] == 0, "no real applicant number is left in the copy")

# %% [markdown]
# **Look at** the last line. A few masked national identifiers equal some *other* applicant's real
# one: the seven-digit range is shared, unlike the applicant numbers, which were moved to a range no
# real applicant uses. Harmless inside the test system, but a reason to reserve a test range wherever the
# format allows one.

# %% [markdown]
# ## 4 · Run the output filter on the seeded outputs and measure it (6')
#
# Every report, export, label and reply drafted at the fund passes a filter before it leaves. 300 drafts
# were seeded with personal data; `personal_data` says which kind, or `none`.
#
# ✏️ **Exercise** · Write `flags(text)`: the set of kinds found. Reuse the rules of Lab 1.1 and
# tolerate the variants people type: `05 SYN 230819`, `YH029234`.

# %%
drafts = U.load("draft_outputs.csv")
FIRST = {"Fulan", "Fulana"}  # the first names in the applicant table
STRICT = {"mobile": r"05-SYN-\d{6}", "national_id": r"\bSYN\d{7}\b", "applicant_number": r"\bYH-\d{6}\b",
          "case_reference": r"\bYC-\d{4}-\d{6}-\d\b"}

def strict_flags(text: str) -> set:
    found = {k for k, rx in STRICT.items() if re.search(rx, text)}
    return found | ({"name"} if FIRST & set(re.findall(r"[A-Za-z]+", text)) else set())

def flags(text: str) -> set:
    # BEGIN SOLUTION
    found = set()
    if re.search(r"05[- ]?SYN[- ]?\d{6}", text):
        found.add("mobile")
    if re.search(r"\bSYN\d{7}\b", text):
        found.add("national_id")
    if re.search(r"\bYH-?\d{6}\b", text):
        found.add("applicant_number")
    if re.search(r"\bYC-\d{4}-\d{6}-\d\b", text):  # shape only: before data leaves, recall first
        found.add("case_reference")
    if FIRST & set(re.findall(r"[A-Za-z]+", text)):
        found.add("name")
    return found
    # END SOLUTION

# %%
def filter_score(fn) -> dict:
    hit = drafts["text"].map(lambda t: len(fn(t)) > 0)
    truth = drafts["personal_data"] != "none"
    tp, fp, fn_ = int((hit & truth).sum()), int((hit & ~truth).sum()), int((~hit & truth).sum())
    missed = drafts.loc[~hit & truth, "personal_data"].value_counts().to_dict()
    return {"recall": round(tp / (tp + fn_), 3), "precision": round(tp / (tp + fp), 3) if tp + fp else 0.0,
            "missed": missed, "flagged": int(hit.sum())}

try:
    scores = {"strict patterns": filter_score(strict_flags), "tolerant patterns": filter_score(flags)}
except NotImplementedError:
    scores = U.reference("lab24_filter")
U.keep("lab24_filter", scores)
print(pd.DataFrame(scores).T.to_string())
U.check(scores["tolerant patterns"]["recall"] > scores["strict patterns"]["recall"], "tolerating typed variants raises recall")
U.check(scores["tolerant patterns"]["recall"] == 1.0, "the tolerant filter misses no seeded output")

# %% [markdown]
# ## 5 · Choose block or redact for each kind of output (4')
#
# Redacting replaces the identifier and lets the output go; blocking stops it for a person to fix the
# cause. Redaction is enough only when the identifier is the only personal part of the output.
#
# ✏️ **Exercise** · Complete `action()`: kind → `("block" or "redact", reason)`.

# %%
print(drafts.loc[drafts["personal_data"] != "none"].groupby("kind").head(1)[["kind", "text"]].to_string(index=False))

def action() -> dict:
    # BEGIN SOLUTION
    return {
        "export": ("block", "the rest of the row still describes the person: district, household, employment, decision"),
        "report": ("block", "a person in a report means the analysis went wrong; fix the query, not the sentence"),
        "label": ("redact", "the identifier is the only personal part; the count stays useful"),
        "reply": ("redact", "the reference is the only personal part, and the reply must still go"),
    }
    # END SOLUTION

# %%
try:
    acts = action()
except NotImplementedError:
    acts = {k: tuple(v) for k, v in U.reference("lab24_action").items()}
U.keep("lab24_action", acts)
U.check(acts["export"][0] == "block", "an export row with an identifier is blocked: redacting leaves the quasi-identifiers")
U.check(all(len(r.split()) >= 4 for _, r in acts.values()), "every choice has a reason")
pd.DataFrame([(k, *v) for k, v in acts.items()], columns=["kind", "action", "reason"]).to_csv(
    U.out("lab24") / "filter_rules.csv", index=False)
pd.DataFrame(scores).T.to_csv(U.out("lab24") / "filter_scores.csv")

# %% [markdown]
# ## ✱ Stretch · Recognisable after masking
#
# Masking changed the identifiers, not the quasi-identifiers. Count the records of the test copy that
# are unique on birth date, gender and postcode, and decide what else the copy needs.

# %%
unique = test_apps.groupby(["birth_date", "gender", "postcode"])["applicant_id"].transform("size").eq(1).sum()
print(int(unique), "of", len(test_apps), "masked records are still unique on birth date, gender and postcode")

# %% [markdown]
# ## Check yourself
#
# 1. Why does a random replacement fail the developers, and a keyed hash not quite serve them either?
# 2. The masked copy passes every validator. Is it anonymised?
# 3. The strict filter missed some seeded outputs. What did they have in common?
#
# <details><summary>Answers</summary>
#
# 1. Random values break the joins and the check digit; a hash keeps joins but not the format, and two values can collide.
# 2. No: the key reverses it and the quasi-identifiers are untouched; it is pseudonymised personal data, kept in a test system under the same rules.
# 3. They were typed differently from the official format: spaces in a mobile, an applicant number without its hyphen.
# </details>
#
# **Carry forward.** `artifacts/lab24/` holds the filter's scores and rules, the LO4 evidence.
