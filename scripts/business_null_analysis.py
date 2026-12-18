
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"
DOC_DIR = BASE_DIR / "documentation"

checks = [
    {
        "dataset": "Loan_Master",
        "file": "Loan_Master.csv",
        "status_column": "Status",
        "date_column": "Approval_Date",
    },
    {
        "dataset": "Loan_Payment_Fact",
        "file": "Loan_Payment_Fact.csv",
        "status_column": "Payment_Status",
        "date_column": "Payment_Date",
    },
]

results = []

for check in checks:

    df = pd.read_csv(
        DATA_DIR / check["file"],
        usecols=[
            check["status_column"],
            check["date_column"],
        ],
    )

    summary = (
        df.groupby(check["status_column"], dropna=False)
        .agg(
            Total_Records=(check["date_column"], "size"),
            Missing_Dates=(check["date_column"],
                           lambda x: x.isna().sum()),
        )
        .reset_index()
    )

    summary.insert(0, "Dataset", check["dataset"])
    summary.insert(1, "Date_Column", check["date_column"])

    results.append(summary)

    print("\n" + "=" * 55)
    print(check["dataset"])
    print("=" * 55)
    print(summary.to_string(index=False))

final_report = pd.concat(results, ignore_index=True)

output = DOC_DIR / "Business_Null_Analysis.csv"
final_report.to_csv(output, index=False)

print("\nReport saved:", output)
