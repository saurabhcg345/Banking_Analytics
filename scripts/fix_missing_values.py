
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CLEAN = BASE / "cleaned_data"
DOCS = BASE / "documentation"

files = list(CLEAN.glob("*.csv"))
issues = []

for file in files:
    df = pd.read_csv(file)

    for column in df.columns:
        count = df[column].isna().sum()

        if count:
            issues.append({
                "Dataset": file.name,
                "Column": column,
                "Missing_Count": count,
                "Action": "Preserved for review"
            })

report = pd.DataFrame(issues)
report.to_csv(DOCS / "Final_Missing_Values_Report.csv", index=False)

print("MISSING VALUE REVIEW COMPLETED")
print(report.to_string(index=False))
print("\nTotal missing cells:", report["Missing_Count"].sum())
