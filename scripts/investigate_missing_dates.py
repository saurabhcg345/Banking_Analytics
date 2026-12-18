
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"
DOC_DIR = BASE_DIR / "documentation"

# Investigate missing approval dates
loans = pd.read_csv(DATA_DIR / "Loan_Master.csv")

loan_issues = loans[
    loans["Approval_Date"].isna()
    & ~loans["Status"].str.strip().str.lower().isin(
        ["pending", "rejected"]
    )
]

loan_issues.to_csv(
    DOC_DIR / "Loan_Missing_Date_Exceptions.csv",
    index=False,
)

# Investigate missing payment dates
payments = pd.read_csv(DATA_DIR / "Loan_Payment_Fact.csv")

payment_issues = payments[
    payments["Payment_Date"].isna()
    & ~payments["Payment_Status"].str.strip().str.lower().eq(
        "missed"
    )
]

payment_issues.to_csv(
    DOC_DIR / "Payment_Missing_Date_Exceptions.csv",
    index=False,
)

print("=" * 55)
print("MISSING DATE EXCEPTION INVESTIGATION")
print("=" * 55)

print("\nLoan exceptions:", len(loan_issues))
print(loan_issues[
    ["Loan_ID", "Status", "Application_Date", "Approval_Date"]
].to_string(index=False))

print("\nPayment exceptions:", len(payment_issues))
print(payment_issues[
    ["Payment_ID", "Loan_ID", "Payment_Status",
     "Due_Date", "Payment_Date"]
].to_string(index=False))

print("\nException reports saved in documentation folder.")
