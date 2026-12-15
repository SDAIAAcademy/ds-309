# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "scikit-learn>=1.6"]
# ///
"""Write the synthetic data of a public housing support fund (the case organisation) into labs/data/ (fixed seed, same files every run).

    cd labs
    uv run python prepare_data.py

Everything is invented. No row describes a real person. Identifiers carry the marker SYN so that
nobody mistakes them for real ones. The planted problems are listed in solutions/answer_key.md.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import roc_auc_score

SEED = 309
HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
N = 60_000
N_TEST = 12_000

REGIONS = [  # name, district code, share, districts (coded labels: no real region is named)
    ("Region R12", "DL", 0.26, 8), ("Region R08", "DH", 0.25, 8), ("Region R04", "DC", 0.15, 7),
    ("Region R07", "DG", 0.07, 5), ("Region R11", "DK", 0.05, 4), ("Region R03", "DA", 0.06, 5),
    ("Region R13", "DM", 0.03, 3), ("Region R05", "DD", 0.02, 3), ("Region R10", "DI", 0.01, 3),
    ("Region R06", "DF", 0.05, 4), ("Region R09", "DJ", 0.02, 3), ("Region R01", "DB", 0.015, 3),
    ("Region R02", "DE", 0.015, 3),
]
# Names are the Arabic placeholders for "so-and-so" (Fulan, Fulana, Al-Fulani), never real names. The lab on
# free-text identifiers needs name-shaped text; the draws below keep their original slot counts, so every other
# column keeps its values.
FIRST_F, FIRST_M, FAMILY = ["Fulana"] * 30, ["Fulan"] * 30, ["Al-Fulani"] * 30


def districts():
    rows = []
    for name, code, share, nd in REGIONS:
        w = np.linspace(1.9, 0.35, nd)  # a few large districts and some small ones in every region
        w = w / w.sum()
        for i in range(nd):
            rows.append({"region": name, "district": f"{code}-{i + 1:02d}", "share": share * w[i]})
    d = pd.DataFrame(rows)
    d["share"] /= d["share"].sum()
    return d


def make_people(rng, n, dist, id_prefix="YH", start=1):
    di = rng.choice(len(dist), size=n, p=dist["share"].to_numpy())
    region = dist["region"].to_numpy()[di]
    district = dist["district"].to_numpy()[di]
    # postcodes: 8 to 14 per district, the first two digits fixed by the district
    pc_counts = 8 + (np.arange(len(dist)) * 7) % 7
    pc = np.array([10000 + (di_ * 150) + rng.integers(0, pc_counts[di_]) for di_ in di])
    gender = np.where(rng.random(n) < 0.34, "F", "M")
    nationality = np.where(rng.random(n) < np.where(gender == "F", 0.12, 0.05), "Non-Saudi", "Saudi")
    age = np.clip(np.round(rng.normal(41, 11, n)), 21, 75).astype(int)
    ref = np.datetime64("2026-07-01")
    birth = ref - (age * 365.25).astype("timedelta64[D]") - rng.integers(0, 365, n).astype("timedelta64[D]")
    marital = np.where(gender == "F",
                       rng.choice(["married", "divorced", "widowed", "single"], n, p=[0.38, 0.30, 0.20, 0.12]),
                       rng.choice(["married", "divorced", "widowed", "single"], n, p=[0.78, 0.08, 0.03, 0.11]))
    hh = np.clip(rng.poisson(np.where(marital == "single", 1.2, 3.8)) + 1, 1, 11)
    employment = rng.choice(["government", "private", "self-employed", "unemployed", "retired"], n,
                            p=[0.29, 0.29, 0.12, 0.16, 0.14])
    employment = np.where((age >= 60) & (rng.random(n) < 0.7), "retired", employment)
    base = {"government": 9800, "private": 8200, "self-employed": 7000, "unemployed": 2600, "retired": 5600}
    med = np.array([base[e] for e in employment]) * np.where(gender == "F", 0.78, 1.0)
    true_income = np.round(med * np.exp(rng.normal(0, 0.5, n)), -1)
    disability = np.where(rng.random(n) < 0.09, "yes", "no")
    social_security = np.where((true_income < 4000) & (rng.random(n) < 0.55), "yes", "no")
    tenure = rng.choice(["renting", "family_home", "other"], n, p=[0.62, 0.30, 0.08])
    rent = np.where(tenure == "renting", np.round(rng.normal(2100, 600, n).clip(700, 6000), -1), 0)
    firsts = np.where(gender == "F", rng.choice(FIRST_F, n), rng.choice(FIRST_M, n))
    father = rng.choice(FIRST_M, n)
    family = rng.choice(FAMILY, n)
    names = [f"{a} {b} {c}" for a, b, c in zip(firsts, father, family)]
    ids = [f"{id_prefix}-{i:06d}" for i in range(start, start + n)]
    nid = [f"SYN{rng.integers(1_000_000, 9_999_999)}" for _ in range(n)]
    mobile = [f"05-SYN-{rng.integers(100000, 999999)}" for _ in range(n)]
    email = [f"{a.lower()}.{c.lower().replace('al-', '')}{rng.integers(10, 999)}@example.org" for a, c in zip(firsts, family)]
    return pd.DataFrame({
        "applicant_id": ids, "national_id": nid, "full_name": names, "mobile": mobile, "email": email,
        "birth_date": pd.to_datetime(birth).strftime("%Y-%m-%d"), "gender": gender, "nationality": nationality,
        "marital_status": marital, "region": region, "district": district, "postcode": pc.astype(str),
        "household_size": hh, "employment": employment, "true_income": true_income,
        "disability_in_household": disability, "social_security": social_security, "tenure": tenure,
        "monthly_rent_sar": rent.astype(int),
    })


NOTES = [
    "Documents complete.", "Lease contract uploaded.", "Awaiting salary certificate.", "Visited branch office.",
    "Income statement checked.", "Requested review of household size.", "", "", "", "",
]


def add_notes(rng, df):
    notes = rng.choice(NOTES, len(df)).astype(object)
    hit = rng.random(len(df)) < 0.04
    for i in np.flatnonzero(hit):
        r = df.iloc[i]
        kind = rng.integers(0, 3)
        if kind == 0:
            notes[i] = f"Called back on {r['mobile']} about the lease."
        elif kind == 1:
            notes[i] = f"Spoke to {r['full_name'].split()[0]} at the branch; brother handles the file."
        else:
            notes[i] = f"Duplicate file found under {r['national_id']}."
    df["case_note"] = notes
    return int(hit.sum())


def decisions(rng, df):
    """The reviewed truth, the recorded income and the officers' historical decisions."""
    n = len(df)
    pc_true = df["true_income"] / df["household_size"]
    limit = np.where(df["disability_in_household"] == "yes", 2200, 1600)
    eligible = (pc_true < limit)
    flip = rng.random(n) < 0.05
    eligible = np.where(flip, ~eligible, eligible)
    df["reviewed_eligible"] = np.where(eligible, 1, 0)
    # measurement: self-employed income is recorded as turnover
    noise = rng.normal(1.0, 0.03, n)
    factor = np.where(df["employment"] == "self-employed", rng.uniform(1.5, 2.0, n), noise)
    recorded = np.round(df["true_income"] * factor, -1)
    female = df["gender"] == "F"
    p_miss = (0.02 + 0.06 * female + 0.03 * (df["employment"] == "self-employed")
              + 0.15 * (female & (df["nationality"] == "Non-Saudi")))
    recorded = np.where(rng.random(n) < p_miss, np.nan, recorded)
    df["monthly_income_sar"] = recorded
    days = rng.integers(0, (np.datetime64("2026-06-30") - np.datetime64("2023-01-01")).astype(int), n)
    df["application_date"] = (np.datetime64("2023-01-01") + days.astype("timedelta64[D]")).astype(str)
    # officers' decisions on the recorded income
    pc_rec = recorded / df["household_size"]
    approve = pc_rec < limit
    approve = np.where(np.isnan(pc_rec), rng.random(n) < 0.35, approve)
    old_rule = (df["application_date"] < "2024-07-01") & (df["tenure"] == "family_home")
    approve = np.where(old_rule & ~(pc_rec < 800), False, approve)  # historical: the pre-2024 rule
    office_bias = (df["region"] == "Region R11") & (df["gender"] == "F") & approve & (rng.random(n) < 0.35)
    approve = np.where(office_bias, False, approve)  # labelling: one office under-approved women-headed households
    officer_noise = rng.random(n) < 0.04
    approve = np.where(officer_noise, ~approve.astype(bool), approve)
    df["officer_decision"] = np.where(approve, "approved", "declined")
    df["office"] = df["region"] + " office"
    return int(old_rule.sum()), int(office_bias.sum())


FEATURES_NUM = ["log_income", "income_missing", "per_capita", "household_size", "age", "monthly_rent_sar"]
FEATURES_CAT = ["tenure", "employment", "region", "marital_status", "disability_in_household", "social_security"]


def model_frame(df):
    x = df.copy()
    inc = x["monthly_income_sar"]
    x["income_missing"] = inc.isna().astype(int)
    fill = inc.fillna(7000)
    x["log_income"] = np.log1p(fill)
    x["per_capita"] = fill / x["household_size"]
    x["age"] = 2026 - pd.to_datetime(x["birth_date"]).dt.year
    return x[FEATURES_NUM + FEATURES_CAT]


def screening_model():
    pre = ColumnTransformer([("num", StandardScaler(), FEATURES_NUM),
                             ("cat", OneHotEncoder(handle_unknown="ignore"), FEATURES_CAT)])
    return make_pipeline(pre, LogisticRegression(max_iter=2000, C=1.0))


def write_csv(df, name):
    if name.endswith(".gz"):
        import gzip
        raw = df.to_csv(index=False, lineterminator="\n").encode("utf-8")
        with open(DATA / name, "wb") as fh, gzip.GzipFile(filename="", mode="wb", fileobj=fh, mtime=0) as gz:
            gz.write(raw)  # a fixed header: the same bytes on every run
    else:
        df.to_csv(DATA / name, index=False, lineterminator="\n")


# ---------------------------------------------------------------- the fund's own identifier formats (v2027.3)
# Applicant number: YH- and six digits. Case reference: YC-<year>-<six digits>-<check digit>, the check digit
# computed with the Luhn rule over the ten digits. Both formats are the fictional fund's own, defined here.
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


def case_ref(applicant_id: str, application_date: str) -> str:
    year, serial = application_date[:4], applicant_id.split("-")[1]
    return f"YC-{year}-{serial}-{luhn_digit(year + serial)}"


def notes_sample(apps: pd.DataFrame, rng) -> pd.DataFrame:
    """Day 1, Lab 1.1: 1,500 case notes labelled by an officer for the fund's two identifier formats."""
    idx = rng.choice(len(apps), 1500, replace=False)
    rows = []
    for j, i in enumerate(idx):
        r = apps.iloc[i]
        parts, has_app, has_case = [], False, False
        u = rng.random(6)
        if u[0] < 0.20:  # an applicant number, written without the hyphen one time in four
            other = apps.iloc[rng.integers(len(apps))]["applicant_id"]
            parts.append(rng.choice(["Linked to file {}.", "Same household as {}.", "Earlier application {} closed."]).format(
                other if rng.random() < 0.75 else other.replace("-", "")))
            has_app = True
        if u[1] < 0.20:  # a case reference, mistyped (wrong check digit) one time in sixteen
            ref = case_ref(r["applicant_id"], r["application_date"])
            if rng.random() < 1 / 16:
                ref = ref[:-1] + str((int(ref[-1]) + 1 + rng.integers(0, 8)) % 10)
            parts.append(rng.choice(["See case {}.", "Appeal filed under case {}.", "Case {} reopened."]).format(ref))
            has_case = True
        if u[2] < 0.10:  # a payment batch: one number for hundreds of applicants, not personal data
            parts.append(f"Paid in batch YC-{rng.integers(2023, 2027)}-{rng.integers(100000, 999999)}.")
        if u[3] < 0.10:  # a voucher number: same shape as a case reference, last digit not a check digit
            parts.append(f"Voucher YC-{rng.integers(2023, 2027)}-{rng.integers(100000, 999999)}-{rng.integers(0, 10)} issued.")
        if u[4] < 0.10:
            parts.append(f"Form YH-F{rng.integers(10, 40)} completed.")
        if u[5] < 0.30 or not parts:
            parts.append(str(rng.choice([n for n in NOTES if n])))
        rng.shuffle(parts)
        rows.append({"note_id": f"N{j + 1:04d}", "case_note": " ".join(parts),
                     "has_applicant_number": int(has_app), "has_case_reference": int(has_case)})
    return pd.DataFrame(rows)


def draft_outputs(apps: pd.DataFrame, rng) -> pd.DataFrame:
    """Day 2, Lab 2.4: 300 draft outputs waiting to leave the fund, seeded with personal data."""
    kinds = ["report", "export", "label", "reply"]
    rows = []
    for j in range(300):
        kind = kinds[j % 4]
        r = apps.iloc[rng.integers(len(apps))]
        district = r["district"]
        n = int(rng.integers(12, 400))
        plain = {
            "report": f"Approvals in {district} rose to {n} this quarter.",
            "export": f"{district},{r['household_size']},{r['employment']},{r['officer_decision']}",
            "label": f"{district}: {n} applications",
            "reply": "Thank you for your message. Your application is under review.",
        }[kind]
        u = rng.random()
        pii, text = "none", plain
        if u < 0.45:
            pii = str(rng.choice(["mobile", "national_id", "applicant_number", "case_reference", "name"]))
            if pii == "mobile":
                val = r["mobile"] if rng.random() < 0.8 else r["mobile"].replace("-", " ")
            elif pii == "national_id":
                val = r["national_id"]
            elif pii == "applicant_number":
                val = r["applicant_id"] if rng.random() < 0.8 else r["applicant_id"].replace("-", "")
            elif pii == "case_reference":
                val = case_ref(r["applicant_id"], r["application_date"])
                if rng.random() < 0.1:
                    val = val[:-1] + str((int(val[-1]) + 3) % 10)
            else:
                val = r["full_name"]
            text = {
                "report": f"{plain} One applicant ({val}) waited 41 days.",
                "export": f"{val},{plain}",
                "label": f"{plain} (largest: {val})",
                "reply": f"{plain} Reference: {val}.",
            }[kind]
        elif u < 0.60:  # decoys: a batch number or a district code where a pattern might fire
            decoy = f"batch YC-{rng.integers(2023, 2027)}-{rng.integers(100000, 999999)}" if rng.random() < 0.5 else f"office {district}"
            text = f"{plain} Source: {decoy}."
        rows.append({"output_id": f"O{j + 1:03d}", "kind": kind, "text": text, "personal_data": pii})
    return pd.DataFrame(rows)


def monthly_log(model, dist, rng) -> pd.DataFrame:
    """Day 3, Lab 3.3: a year of the screening model in service, 2,500 applications a month, with an audit sample drawn by lot.
    From month 8 a new upload form loses the income document of many non-Saudi women applicants."""
    months = pd.period_range("2025-07", "2026-06", freq="M").astype(str)
    frames = []
    for m, month in enumerate(months, 1):
        d = make_people(rng, 2500, dist, id_prefix=f"YM{m:02d}", start=1)
        decisions(rng, d)
        if m >= 8:
            hit = (d["gender"] == "F") & (d["nationality"] == "Non-Saudi") & (rng.random(len(d)) < 0.45)
            d.loc[hit, "monthly_income_sar"] = np.nan
        d["score"] = np.round(model.predict_proba(model_frame(d))[:, 1], 4)
        d["month"] = month
        d["group"] = np.where(d["gender"] == "F", "women", "men") + ", " + np.where(d["nationality"] == "Saudi", "Saudi", "non-Saudi")
        d["audit_sample"] = 0
        for g, sub in d.groupby("group"):  # 50 a month from each group, drawn by lot whatever the score
            d.loc[rng.choice(sub.index.to_numpy(), min(50, len(sub)), replace=False), "audit_sample"] = 1
        frames.append(d)
    log = pd.concat(frames, ignore_index=True)
    log["passed"] = (log["score"] >= 0.5).astype(int)
    log["income_missing"] = log["monthly_income_sar"].isna().astype(int)
    log["reviewed_eligible"] = np.where(log["audit_sample"] == 1, log["reviewed_eligible"].astype(float), np.nan)
    return log[["month", "applicant_id", "gender", "nationality", "group", "employment", "income_missing",
                "score", "passed", "audit_sample", "reviewed_eligible"]]


def payments(apps: pd.DataFrame, rng) -> pd.DataFrame:
    """Day 2, Lab 2.4: the payments table the developers' test system joins to the applicants."""
    ok = apps[apps["officer_decision"] == "approved"]
    pick = ok.iloc[rng.choice(len(ok), 8000, replace=False)]
    return pd.DataFrame({"applicant_id": pick["applicant_id"].to_numpy(),
                         "case_reference": [case_ref(a, d) for a, d in zip(pick["applicant_id"], pick["application_date"])],
                         "month": rng.choice(pd.period_range("2026-01", "2026-06", freq="M").astype(str), len(pick)),
                         "amount_sar": (np.round(rng.normal(1500, 300, len(pick)).clip(500, 3000), -1)).astype(int)})


def main():
    rng = np.random.default_rng(SEED)
    DATA.mkdir(exist_ok=True)
    (DATA / "reference").mkdir(exist_ok=True)
    dist = districts()
    df = make_people(rng, N, dist)
    n_notes = add_notes(rng, df)
    n_old, n_office = decisions(rng, df)

    # the applicant table, as the fund holds it (the true income stays in the generator)
    cols = ["applicant_id", "national_id", "full_name", "mobile", "email", "birth_date", "gender", "nationality",
            "marital_status", "region", "district", "postcode", "household_size", "employment",
            "monthly_income_sar", "disability_in_household", "social_security", "tenure", "monthly_rent_sar",
            "application_date", "office", "officer_decision", "case_note"]
    applicants = df[cols]
    write_csv(applicants, "applicants.csv.gz")

    # pseudonyms for the research extract (a keyed code, the key held by the data protection officer)
    order = rng.permutation(N)
    df["pseudo_id"] = ""
    df.loc[df.index[order], "pseudo_id"] = [f"R{i:05d}" for i in range(N)]
    release_a = df[["pseudo_id", "birth_date", "gender", "nationality", "postcode", "district", "region",
                    "household_size", "employment", "monthly_income_sar", "disability_in_household",
                    "social_security", "officer_decision"]].sort_values("pseudo_id")
    write_csv(release_a, "release_a_research_extract.csv.gz")

    # a public register that overlaps 3,000 applicants (a synthetic volunteers register published online)
    overlap = rng.choice(N, 3000, replace=False)
    others = make_people(rng, 6000, dist, id_prefix="VX", start=1)
    reg_app = df.iloc[overlap][["full_name", "birth_date", "gender", "postcode", "pseudo_id"]].copy()
    reg_oth = others[["full_name", "birth_date", "gender", "postcode"]].copy()
    reg_oth["pseudo_id"] = ""
    register = pd.concat([reg_app, reg_oth]).sample(frac=1, random_state=SEED).reset_index(drop=True)
    register.insert(0, "register_id", [f"VR-{i:05d}" for i in range(len(register))])
    write_csv(register[["register_id", "full_name", "birth_date", "gender", "postcode"]], "public_register.csv")
    write_csv(register[["register_id", "pseudo_id"]], "reference/linkage_truth.csv")

    # Day 3: the screening model, trained on the officers' decisions, scored on 12,000 reviewed applications
    test_idx = rng.choice(N, N_TEST, replace=False)
    is_test = np.zeros(N, bool)
    is_test[test_idx] = True
    train = df[~is_test].copy()
    test = df[is_test].copy()
    model = screening_model()
    y_train = (train["officer_decision"] == "approved").astype(int)
    model.fit(model_frame(train), y_train)
    test["score"] = np.round(model.predict_proba(model_frame(test))[:, 1], 4)
    train_cols = ["applicant_id", "birth_date", "gender", "nationality", "marital_status", "region", "district",
                  "household_size", "employment", "monthly_income_sar", "disability_in_household",
                  "social_security", "tenure", "monthly_rent_sar", "application_date", "officer_decision"]
    write_csv(train[train_cols], "screening_train.csv.gz")
    test["age_band"] = pd.cut(2026 - pd.to_datetime(test["birth_date"]).dt.year, [0, 30, 40, 50, 60, 120],
                              labels=["21-30", "31-40", "41-50", "51-60", "61+"], right=True).astype(str)
    test_cols = ["applicant_id", "gender", "nationality", "region", "age_band", "marital_status", "employment",
                 "tenure", "household_size", "monthly_income_sar", "disability_in_household", "social_security",
                 "application_date", "office", "officer_decision", "reviewed_eligible", "score", "monthly_rent_sar"]
    write_csv(test[test_cols], "screening_scored_test.csv")

    # the modelling lead's validation report: officers' decisions, two urban regions only
    urban = test["region"].isin(["Region R12", "Region R08"])
    y_off = (test["officer_decision"] == "approved").astype(int)
    pred = (test["score"] >= 0.5).astype(int)
    report = {
        "model": "Eligibility screening model", "version": "1.3", "author": "the modelling lead",
        "validation_set": "applications of 2025 and 2026 from Regions R12 and R08, labelled by officers' decisions",
        "rows": int(urban.sum()),
        "accuracy": round(float((pred[urban] == y_off[urban]).mean()), 3),
        "auc": round(float(roc_auc_score(y_off[urban], test.loc[urban, "score"])), 3),
        "threshold": 0.5,
    }
    (DATA / "screening_validation_report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")

    # deployment log: the screening model auto-declines low scores; only applications passed to an officer get a reviewed label
    dep = make_people(rng, 9000, dist, id_prefix="YD", start=1)
    decisions(rng, dep)
    dep["score"] = np.round(model.predict_proba(model_frame(dep))[:, 1], 4)
    dep["route"] = np.where(dep["score"] < 0.2, "auto-declined", "officer review")
    dep["label_available"] = np.where(dep["route"] == "officer review", "yes", "no")
    dep["score_band"] = pd.cut(dep["score"], [0, 0.2, 0.4, 0.6, 0.8, 1.0001], right=False,
                               labels=["0.0-0.2", "0.2-0.4", "0.4-0.6", "0.6-0.8", "0.8-1.0"]).astype(str)
    write_csv(dep[["applicant_id", "gender", "employment", "tenure", "score", "score_band", "route",
                   "label_available"]], "screening_deployment_log.csv")

    # Day 4.4: the peer's notebook result
    peer = test[test["monthly_income_sar"].notna()]
    pp = peer["score"] >= 0.45
    def fnr(d, p):
        pos = d["reviewed_eligible"] == 1
        return float((~p[pos]).mean())
    f_w = fnr(peer[peer["gender"] == "F"], pp[peer["gender"] == "F"])
    f_m = fnr(peer[peer["gender"] == "M"], pp[peer["gender"] == "M"])
    claims = {"author": "a participant of an earlier cohort", "claim": "The screening model misses eligible men more often than eligible women",
              "fnr_women": round(f_w, 3), "fnr_men": round(f_m, 3), "gap": round(f_w - f_m, 3),
              "interval": "bootstrap, 200 resamples", "data": "data/screening_scored_test.csv"}
    (DATA / "peer").mkdir(exist_ok=True)
    (DATA / "peer" / "peer_results.json").write_text(json.dumps(claims, indent=2) + "\n", encoding="utf-8", newline="\n")

    # Day 3.3: an income audit of 600 reviewed applications (verified income against recorded income)
    audit_rng = np.random.default_rng(SEED + 1)
    audit = test.iloc[audit_rng.choice(len(test), 600, replace=False)]
    audit = audit.assign(verified_income_sar=audit["true_income"])
    write_csv(audit[["applicant_id", "employment", "monthly_income_sar", "verified_income_sar"]], "income_audit.csv")

    # v2027.3: Lab 1.1 (the fund's formats), Lab 2.4 (masking and filters), Lab 3.3 (a year in service).
    # Independent seeds, so every file above stays byte for byte the same.
    write_csv(notes_sample(applicants, np.random.default_rng(SEED + 11)), "case_notes_labelled.csv")
    write_csv(draft_outputs(applicants, np.random.default_rng(SEED + 12)), "draft_outputs.csv")
    write_csv(payments(applicants, np.random.default_rng(SEED + 13)), "payments.csv")
    write_csv(monthly_log(model, dist, np.random.default_rng(SEED + 74)), "screening_monthly_log.csv.gz")

    # facts for the trainer's answer key
    facts = {
        "applicants": N, "notes_with_identifiers": n_notes, "old_rule_rows": n_old, "office_flips": n_office,
        "test_rows": N_TEST, "train_rows": int((~is_test).sum()), "register_rows": len(register),
        "register_applicants": 3000, "validation_report": report,
        "test_base_rate": round(float(test["reviewed_eligible"].mean()), 3),
        "test_auc_vs_reviewed": round(float(roc_auc_score(test["reviewed_eligible"], test["score"])), 3),
    }
    (DATA / "reference" / "generator_facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(facts, indent=2))


if __name__ == "__main__":
    main()
