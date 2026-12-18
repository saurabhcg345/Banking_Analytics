
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "cleaned_data"
DOCS = BASE / "documentation"

checks = []

def add_check(name, result, details):
    checks.append({
        "Validation": name,
        "Result": "PASS" if result else "REVIEW",
        "Details": details
    })

# Load datasets
customers = pd.read_csv(DATA / "Customer_Master.csv")
accounts = pd.read_csv(DATA / "Account_Master.csv")
loans = pd.read_csv(DATA / "Loan_Master.csv")
payments = pd.read_csv(DATA / "Loan_Payment_Fact.csv")
transactions = pd.read_csv(DATA / "Transaction_Fact.csv")

# Duplicate checks
for filename in DATA.glob("*.csv"):
    df = pd.read_csv(filename)
    add_check(
        filename.name + " duplicate rows",
        df.duplicated().sum() == 0,
        f"{df.duplicated().sum()} duplicates"
    )

# Credit scores
invalid = (
    (customers["Credit_Score"] < 300) |
    (customers["Credit_Score"] > 900)
).sum()
add_check("Credit scores", invalid == 0, f"{invalid} invalid")

# Negative financial values
add_check("Negative EMI", (payments["EMI_Amount"] < 0).sum() == 0,
          f"{(payments['EMI_Amount'] < 0).sum()} remaining")

add_check("Negative loan outstanding",
          (loans["Outstanding_Amount"] < 0).sum() == 0,
          f"{(loans['Outstanding_Amount'] < 0).sum()} remaining")

add_check("Negative transaction amounts",
          (transactions["Amount"] < 0).sum() == 0,
          f"{(transactions['Amount'] < 0).sum()} remaining")

# Foreign key checks
add_check("Account customer references",
          accounts["Customer_ID"].isin(customers["Customer_ID"]).all(),
          "Account customer IDs checked")

add_check("Payment loan references",
          payments["Loan_ID"].isin(loans["Loan_ID"]).all(),
          "Payment loan IDs checked")

# Outstanding date exceptions
loan_dates = loans[
    loans["Approval_Date"].isna() &
    loans["Status"].isin(["Approved", "Active", "Closed"])
].shape[0]

payment_dates = payments[
    payments["Payment_Date"].isna() &
    (payments["Payment_Status"] != "Missed")
].shape[0]

add_check("Loan date exceptions", loan_dates == 0,
          f"{loan_dates} require business review")

add_check("Payment date exceptions", payment_dates == 0,
          f"{payment_dates} require business review")

report = pd.DataFrame(checks)
report.to_csv(DOCS / "Final_Data_Quality_Audit.csv", index=False)

print("\nFINAL DATA QUALITY AUDIT")
print("=" * 55)
print(report.to_string(index=False))
print("\nAudit report saved successfully.")
