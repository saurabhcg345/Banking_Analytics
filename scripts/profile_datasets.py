
from pathlib import Path

import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"
DOC_DIR = BASE_DIR / "documentation"

DOC_DIR.mkdir(exist_ok=True)

# Dataset names and their primary keys
DATASETS = {
    "Customer_Master": ("Customer_Master.csv", "Customer_ID"),
    "Branch_Master": ("Branch_Master.csv", "Branch_ID"),
    "Employee_Master": ("Employee_Master.csv", "Employee_ID"),
    "Account_Master": ("Account_Master.csv", "Account_ID"),
    "Loan_Master": ("Loan_Master.csv", "Loan_ID"),
    "Loan_Payment_Fact": ("Loan_Payment_Fact.csv", "Payment_ID"),
    "Transaction_Fact": ("Transaction_Fact.csv", "Transaction_ID"),
}

CHUNK_SIZE = 100_000

report = []

print("=" * 60)
print("ABC BANK - DATA PROFILING")
print("=" * 60)

for dataset_name, (filename, primary_key) in DATASETS.items():

    file_path = DATA_DIR / filename

    print(f"\nProfiling: {dataset_name}")

    total_records = 0
    missing_counts = {}
    data_types = {}
    unique_values = {}
    seen_primary_keys = set()
    duplicate_primary_keys = 0

    for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):

        total_records += len(chunk)

        for column in chunk.columns:

            # Count missing values
            missing_counts[column] = (
                missing_counts.get(column, 0)
                + chunk[column].isna().sum()
            )

            # Capture detected data type
            data_types[column] = str(chunk[column].dtype)

            # Count distinct non-missing values
            if column not in unique_values:
                unique_values[column] = set()

            unique_values[column].update(
                chunk[column].dropna().astype(str).unique()
            )

        # Check duplicate primary keys across all chunks
        for key in chunk[primary_key].dropna().astype(str):

            if key in seen_primary_keys:
                duplicate_primary_keys += 1
            else:
                seen_primary_keys.add(key)

    # Create one report row per column
    for column in data_types:

        missing_count = int(missing_counts[column])

        missing_percentage = (
            (missing_count / total_records) * 100
            if total_records else 0
        )

        report.append({
            "Dataset": dataset_name,
            "Column": column,
            "Detected_Data_Type": data_types[column],
            "Total_Records": total_records,
            "Missing_Count": missing_count,
            "Missing_Percentage": round(missing_percentage, 2),
            "Unique_Values": len(unique_values[column]),
            "Duplicate_Primary_Key_Records": (
                duplicate_primary_keys
                if column == primary_key else ""
            )
        })

    print(f"Records: {total_records:,}")
    print(f"Duplicate primary keys: {duplicate_primary_keys:,}")
    print("Completed.")

# Export profiling report
report_df = pd.DataFrame(report)

output_file = DOC_DIR / "Data_Profiling_Report.csv"

report_df.to_csv(output_file, index=False)

print("\n" + "=" * 60)
print("DATA PROFILING COMPLETED")
print("=" * 60)

print(f"Report saved at: {output_file}")
print(f"Total columns profiled: {len(report_df)}")
