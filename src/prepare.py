"""Build the local analysis tables. Run from any directory."""
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
OUT = ROOT / "data/processed"


def load(name, key):
    frame = pd.read_csv(RAW / name, encoding="utf-8-sig")
    for col in frame.select_dtypes(include=["object", "string"]):
        frame[col] = frame[col].str.strip().replace("", pd.NA)
    if frame.empty or frame[key].duplicated().any() or frame.isna().any().any():
        raise ValueError(f"Check {name} for missing values or duplicate {key}")
    return frame


def prepare():
    people = load("borrower_profiles.csv", "borrower_id")
    loans = load("loan_applications.csv", "loan_id")
    loans["application_date"] = pd.to_datetime(loans.application_date, errors="raise")
    if not loans.defaulted.isin([0, 1]).all() or not (
        loans.defaulted == loans.loan_status.eq("Default").astype(int)
    ).all():
        raise ValueError("Review outcome encoding before analysis")
    joined = loans.merge(people, on="borrower_id", how="left",
                         validate="many_to_one", indicator=True)
    if not joined["_merge"].eq("both").all():
        raise ValueError("Unmatched borrower IDs")
    OUT.mkdir(exist_ok=True, parents=True)
    with sqlite3.connect(OUT / "loans.db") as db:
        for name, frame in [("borrowers", people), ("loans", loans)]:
            frame.to_sql(name, db, index=False, if_exists="replace")
        result = pd.read_sql_query((ROOT / "sql/check.sql").read_text(), db)
        if result.matched.iloc[0] != len(loans) or result.defaults.iloc[0] != loans.defaulted.sum():
            raise ValueError("SQL and pandas totals disagree")
    joined.drop(columns="_merge").to_csv(OUT / "joined.csv", index=False)
    print(result.to_string(index=False))


if __name__ == "__main__":
    prepare()
