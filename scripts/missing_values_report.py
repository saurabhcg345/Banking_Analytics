
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_FILE = BASE_DIR / "documentation" / "Data_Profiling_Report.csv"

df = pd.read_csv(REPORT_FILE)

missing_df = df[df["Missing_Count"] > 0].copy()

missing_df = missing_df[
    [
        "Dataset",
        "Column",
        "Total_Records",
        "Missing_Count",
        "Missing_Percentage",
    ]
]

missing_df = missing_df.sort_values(
    by=["Dataset", "Missing_Count"],
    ascending=[True, False],
)

output_file = (
    BASE_DIR / "documentation" / "Missing_Values_Report.csv"
)

missing_df.to_csv(output_file, index=False)

print("=" * 50)
print("MISSING VALUES REPORT")
print("=" * 50)

print(missing_df.to_string(index=False))

print("\nReport saved successfully:")
print(output_file)
