
from pathlib import Path
import pandas as pd
import json

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
JOB_MARKET = ROOT / "data" / "job_market"

PROCESSED.mkdir(parents=True, exist_ok=True)

def load_csv(path):
    if not path.exists():
        print(f"Missing: {path}")
        return None

    df = pd.read_csv(path)
    print(f"\nLoaded: {path.name}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    return df

def inspect_dataset(name, df, target=None):
    print(f"\n{'=' * 55}")
    print(name)
    print("=" * 55)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum().to_string())

    print("\nDuplicate rows:", df.duplicated().sum())

    if target and target in df.columns:
        print(f"\n{target} distribution:")
        print(df[target].value_counts(dropna=False).to_string())

    audit = pd.DataFrame({
        "column": df.columns,
        "dtype": df.dtypes.astype(str).values,
        "missing": df.isnull().sum().values,
        "unique": df.nunique().values
    })

    audit.to_csv(
        PROCESSED / f"{name.lower().replace(' ', '_')}_audit.csv",
        index=False
    )

    return df

# 1. Original career dataset
original = load_csv(
    RAW / "Career_Path_Dataset_with_Career.csv"
)

if original is not None:
    inspect_dataset(
        "Original Career Dataset",
        original,
        "Suggested_Career_Path"
    )

# 2. Student career dataset
student = load_csv(
    RAW / "student_career_success_dataset.csv"
)

if student is not None:
    inspect_dataset(
        "Student Career Dataset",
        student,
        "Career_Field"
    )

# 3. Indian job market dataset
excel_files = list(JOB_MARKET.glob("*.xlsx"))

if excel_files:
    job = pd.read_excel(excel_files[0])

    inspect_dataset(
        "Indian Job Market Dataset",
        job
    )
else:
    print("\nIndian job-market Excel file not found.")

print("\nDATASET INSPECTION COMPLETED.")
print("Audit reports saved in data/processed/")
