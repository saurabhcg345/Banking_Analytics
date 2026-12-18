
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "datasets"
CLEAN = BASE / "cleaned_data"
DOCS = BASE / "documentation"

CLEAN.mkdir(exist_ok=True)
DOCS.mkdir(exist_ok=True)

FILES = {
    "Customer_Master": ("Customer_Master.csv", "Customer_ID"),
    "Branch_Master": ("Branch_Master.csv", "Branch_ID"),
    "Employee_Master": ("Employee_Master.csv", "Employee_ID"),
    "Account_Master": ("Account_Master.csv", "Account_ID"),
    "Loan_Master": ("Loan_Master.csv", "Loan_ID"),
    "Loan_Payment_Fact": ("Loan_Payment_Fact.csv", "Payment_ID"),
    "Transaction_Fact": ("Transaction_Fact.csv", "Transaction_ID"),
}

summary = []
issues = []

# Columns whose text values should be standardised
LOWERCASE_COLUMNS = {
    "Gender", "Account_Type", "Status", "Transaction_Type",
    "Channel", "Merchant_Category", "Loan_Type",
    "Payment_Status", "Customer_Segment", "Risk_Category",
    "Region", "Department", "Designation", "Occupation",
    "State", "City"
}

# Columns containing financial values
FINANCIAL_COLUMNS = {
    "Annual_Income", "Balance", "Minimum_Balance",
    "Amount", "Loan_Amount", "Outstanding_Amount",
    "Interest_Rate", "EMI_Amount", "Principal", "Interest"
}

for name, (filename, primary_key) in FILES.items():

    print(f"\nCleaning {name}...")

    df = pd.read_csv(RAW / filename)

    original_count = len(df)

    # Remove completely duplicated rows
    exact_duplicates = int(df.duplicated().sum())
    df = df.drop_duplicates()

    # Remove duplicate primary keys, keeping first occurrence
    duplicate_keys = int(
        df[primary_key].duplicated(keep="first").sum()
    )
    df = df.drop_duplicates(subset=[primary_key], keep="first")

    # Standardise text fields
    for column in df.select_dtypes(include=["object"]).columns:
        df[column] = df[column].apply(
            lambda x: x.strip() if isinstance(x, str) else x
        )

        if column in LOWERCASE_COLUMNS:
            df[column] = df[column].apply(
                lambda x: x.title() if isinstance(x, str) else x
            )

    # Identify negative financial values; do not alter them
    for column in FINANCIAL_COLUMNS.intersection(df.columns):
        negative_count = int((df[column] < 0).sum())

        if negative_count:
            issues.append({
                "Dataset": name,
                "Column": column,
                "Issue": "Negative financial value",
                "Affected_Records": negative_count,
                "Action": "Flagged; not automatically changed"
            })

    # Save cleaned copy
    output_file = CLEAN / filename
    df.to_csv(output_file, index=False)

    summary.append({
        "Dataset": name,
        "Original_Records": original_count,
        "Exact_Duplicate_Rows": exact_duplicates,
        "Duplicate_Primary_Keys_Removed": duplicate_keys,
        "Cleaned_Records": len(df),
        "Records_Removed": original_count - len(df),
        "Remaining_Missing_Cells": int(df.isna().sum().sum())
    })

    print(f"Original: {original_count:,}")
    print(f"Cleaned: {len(df):,}")
    print(f"Saved: {output_file}")

# Export cleaning summary
pd.DataFrame(summary).to_csv(
    DOCS / "Data_Cleaning_Summary.csv", index=False
)

pd.DataFrame(issues).to_csv(
    DOCS / "Data_Cleaning_Issues.csv", index=False
)

print("\n" + "=" * 55)
print("DATA CLEANING COMPLETED")
print("=" * 55)

print(pd.DataFrame(summary).to_string(index=False))
print("\nReports saved in documentation folder.")
