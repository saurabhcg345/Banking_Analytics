
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CLEAN = BASE / "cleaned_data"
DOCS = BASE / "documentation"

loans = pd.read_csv(CLEAN / "Loan_Master.csv")
payments = pd.read_csv(CLEAN / "Loan_Payment_Fact.csv")

loan_issues = loans[
    loans["Approval_Date"].isna() &
    loans["Status"].isin(["Approved", "Active", "Closed"])
].copy()

payment_issues = payments[
    payments["Payment_Date"].isna() &
    (payments["Payment_Status"] != "Missed")
].copy()

loan_issues.to_csv(DOCS / "Final_Loan_Date_Exceptions.csv", index=False)
payment_issues.to_csv(DOCS / "Final_Payment_Date_Exceptions.csv", index=False)

print("DATE EXCEPTION REVIEW")
print("Missing approval dates needing review:", len(loan_issues))
print("Missing payment dates needing review:", len(payment_issues))
print("No dates were invented or changed.")
