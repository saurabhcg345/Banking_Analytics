
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CLEAN = BASE / "cleaned_data"
DOCS = BASE / "documentation"

checks = {
    "Account_Master.csv": ["Balance", "Minimum_Balance"],
    "Loan_Master.csv": ["Loan_Amount", "Outstanding_Amount"],
    "Loan_Payment_Fact.csv": ["EMI_Amount", "Principal", "Interest"],
    "Transaction_Fact.csv": ["Amount"],
    "Customer_Master.csv": ["Annual_Income"],
}

issues = []

for filename, columns in checks.items():
    df = pd.read_csv(CLEAN / filename)

    for column in columns:
        negative = df[df[column] < 0]

        if not negative.empty:
            for _, row in negative.iterrows():
                issues.append({
                    "Dataset": filename,
                    "Record_ID": row.iloc[0],
                    "Column": column,
                    "Negative_Value": row[column]
                })

report = pd.DataFrame(issues)

report.to_csv(DOCS / "Negative_Values_Report.csv", index=False)

print("NEGATIVE VALUE INVESTIGATION")
print("----------------------------")
print(f"Total negative values: {len(report)}")
print(report.groupby(["Dataset", "Column"]).size())
print("\nReport saved:", DOCS / "Negative_Values_Report.csv")
