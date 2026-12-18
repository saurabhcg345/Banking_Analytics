
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CLEAN = BASE / "cleaned_data"

# Categorical missing values
categorical = {
    "Customer_Master.csv": ["City"],
    "Branch_Master.csv": ["Branch_Manager"],
    "Employee_Master.csv": ["Department"],
    "Transaction_Fact.csv": ["Merchant_Category"],
}

for filename, columns in categorical.items():
    path = CLEAN / filename
    df = pd.read_csv(path)

    for col in columns:
        df[col] = df[col].fillna("Unknown")

    df.to_csv(path, index=False)

# Numeric missing values: median imputation
numeric = {
    "Customer_Master.csv": ["Annual_Income"],
    "Loan_Master.csv": ["Interest_Rate"],
}

for filename, columns in numeric.items():
    path = CLEAN / filename
    df = pd.read_csv(path)

    for col in columns:
        median = df[col].median()
        df[col] = df[col].fillna(median)
        print(filename, col, "median:", median)

    df.to_csv(path, index=False)

print("\nSELECTED MISSING VALUES CLEANED")
print("Balance and date exceptions preserved for review.")
