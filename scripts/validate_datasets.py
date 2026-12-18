
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"
REPORT_DIR = BASE_DIR / "documentation"

REPORT_DIR.mkdir(exist_ok=True)

CHUNK_SIZE = 100_000

# Primary keys and foreign-key relationships
CONFIG = {
    "Customer_Master": {
        "pk": "Customer_ID",
    },
    "Branch_Master": {
        "pk": "Branch_ID",
    },
    "Employee_Master": {
        "pk": "Employee_ID",
        "fk": {"Branch_ID": "Branch_Master"},
    },
    "Account_Master": {
        "pk": "Account_ID",
        "fk": {
            "Customer_ID": "Customer_Master",
            "Branch_ID": "Branch_Master",
        },
    },
    "Loan_Master": {
        "pk": "Loan_ID",
        "fk": {
            "Customer_ID": "Customer_Master",
            "Branch_ID": "Branch_Master",
        },
    },
    "Loan_Payment_Fact": {
        "pk": "Payment_ID",
        "fk": {
            "Loan_ID": "Loan_Master",
            "Customer_ID": "Customer_Master",
        },
        "match": ("Loan_ID", "Customer_ID", "Loan_Master"),
    },
    "Transaction_Fact": {
        "pk": "Transaction_ID",
        "fk": {
            "Account_ID": "Account_Master",
            "Customer_ID": "Customer_Master",
        },
        "match": ("Account_ID", "Customer_ID", "Account_Master"),
    },
}

# Load master keys for relationship validation
master_keys = {}

for table in [
    "Customer_Master",
    "Branch_Master",
    "Employee_Master",
    "Account_Master",
    "Loan_Master",
]:
    file_path = DATA_DIR / f"{table}.csv"
    df = pd.read_csv(file_path, dtype=str)

    master_keys[table] = {}

    for column in df.columns:
        if column.endswith("_ID"):
            master_keys[table][column] = set(
                df[column].dropna()
            )

# Build parent-child ownership mappings
account_owners = pd.read_csv(
    DATA_DIR / "Account_Master.csv",
    dtype=str,
    usecols=["Account_ID", "Customer_ID"],
).set_index("Account_ID")["Customer_ID"].to_dict()

loan_owners = pd.read_csv(
    DATA_DIR / "Loan_Master.csv",
    dtype=str,
    usecols=["Loan_ID", "Customer_ID"],
).set_index("Loan_ID")["Customer_ID"].to_dict()

# Validate every dataset
inventory = []

for table, rules in CONFIG.items():

    file_path = DATA_DIR / f"{table}.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"Missing file: {file_path}")

    columns = len(pd.read_csv(file_path, nrows=0).columns)

    total_records = 0
    missing_cells = 0
    duplicate_pk = 0
    invalid_fk = 0
    relationship_mismatches = 0

    seen_primary_keys = set()
    pk = rules["pk"]

    for chunk in pd.read_csv(
        file_path,
        dtype=str,
        chunksize=CHUNK_SIZE
    ):

        total_records += len(chunk)
        missing_cells += int(chunk.isna().sum().sum())

        # Primary key duplicate check
        for value in chunk[pk].dropna():
            if value in seen_primary_keys:
                duplicate_pk += 1
            else:
                seen_primary_keys.add(value)

        # Foreign key checks
        for column, parent_table in rules.get("fk", {}).items():

            valid_values = master_keys[parent_table][column]

            invalid_fk += int(
                (~chunk[column].isin(valid_values)
                 & chunk[column].notna()).sum()
            )

        # Verify customer ownership of accounts and loans
        match = rules.get("match")

        if match:
            child_column, customer_column, parent_table = match

            if parent_table == "Account_Master":
                ownership = account_owners
            else:
                ownership = loan_owners

            expected_customer = chunk[child_column].map(ownership)

            relationship_mismatches += int(
                (
                    expected_customer.notna()
                    & chunk[customer_column].notna()
                    & (expected_customer != chunk[customer_column])
                ).sum()
            )

    inventory.append({
        "Dataset": table,
        "Records": total_records,
        "Columns": columns,
        "Missing_Cells": missing_cells,
        "Duplicate_Primary_Key_Records": duplicate_pk,
        "Invalid_Foreign_Key_Records": invalid_fk,
        "Relationship_Mismatches": relationship_mismatches,
    })

# Create reports
report = pd.DataFrame(inventory)

inventory_file = REPORT_DIR / "Dataset_Inventory_Report.csv"
report.to_csv(inventory_file, index=False)

print("\nABC BANK - DATA INVENTORY & QUALITY REPORT")
print("=" * 65)
print(report.to_string(index=False))
print("=" * 65)

print("\nTOTAL RECORDS:", f"{report['Records'].sum():,}")
print("TOTAL MISSING CELLS:", f"{report['Missing_Cells'].sum():,}")
print(
    "DUPLICATE PRIMARY KEY RECORDS:",
    f"{report['Duplicate_Primary_Key_Records'].sum():,}"
)
print(
    "INVALID FOREIGN KEY RECORDS:",
    f"{report['Invalid_Foreign_Key_Records'].sum():,}"
)
print(
    "RELATIONSHIP MISMATCHES:",
    f"{report['Relationship_Mismatches'].sum():,}"
)

print("\nReport saved to:")
print(inventory_file)
print("\nVALIDATION COMPLETED!")
