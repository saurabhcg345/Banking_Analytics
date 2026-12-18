
import random
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"

CUSTOMER_FILE = DATA_DIR / "Customer_Master.csv"
BRANCH_FILE = DATA_DIR / "Branch_Master.csv"
OUTPUT_FILE = DATA_DIR / "Loan_Master.csv"

TOTAL_LOANS = 25000

customers = pd.read_csv(CUSTOMER_FILE)
branches = pd.read_csv(BRANCH_FILE)

customer_ids = customers["Customer_ID"].dropna().tolist()
branch_ids = branches["Branch_ID"].dropna().tolist()

loan_types = ["Personal", "Home", "Car", "Education", "Business"]
statuses = ["Approved", "Rejected", "Pending", "Active", "Closed"]

loans = []

for i in range(1, TOTAL_LOANS + 1):

    application_date = pd.Timestamp(
        "2020-01-01"
    ) + pd.Timedelta(days=random.randint(0, 2520))

    status = random.choice(statuses)

    if status in ["Approved", "Active", "Closed"]:
        approval_date = application_date + pd.Timedelta(
            days=random.randint(1, 30)
        )
    else:
        approval_date = pd.NaT

    loan_amount = round(random.uniform(50000, 5000000), 2)
    outstanding = round(
        loan_amount * random.uniform(0, 1), 2
    )

    if status in ["Rejected", "Pending"]:
        outstanding = 0

    loans.append({
        "Loan_ID": f"LOAN{i:06d}",
        "Customer_ID": random.choice(customer_ids),
        "Branch_ID": random.choice(branch_ids),
        "Loan_Type": random.choice(loan_types),
        "Application_Date": application_date.date(),
        "Approval_Date": (
            approval_date.date()
            if pd.notna(approval_date)
            else None
        ),
        "Loan_Amount": loan_amount,
        "Interest_Rate": round(random.uniform(6, 18), 2),
        "Tenure_Months": random.choice(
            [12, 24, 36, 60, 84, 120, 180, 240]
        ),
        "Status": status,
        "Outstanding_Amount": outstanding
    })

df = pd.DataFrame(loans)

# Introduce controlled data-quality issues

missing_rate = df.sample(n=30, random_state=10).index
df.loc[missing_rate, "Interest_Rate"] = np.nan

negative_outstanding = df.sample(n=20, random_state=20).index
df.loc[negative_outstanding, "Outstanding_Amount"] = -1000

dirty_status = df.sample(n=30, random_state=30).index
df.loc[dirty_status, "Status"] = " approved "

df.to_csv(OUTPUT_FILE, index=False)

print("ABC BANK - LOAN DATASET GENERATED")
print("---------------------------------")
print(f"Total loans: {len(df):,}")
print(f"Unique customers: {df['Customer_ID'].nunique():,}")
print(f"Invalid customer IDs: {(~df['Customer_ID'].isin(customer_ids)).sum()}")
print(f"Invalid branch IDs: {(~df['Branch_ID'].isin(branch_ids)).sum()}")
print(f"Saved to: {OUTPUT_FILE}")
print("---------------------------------")
print(df.head())
print("---------------------------------")
print("Loan dataset generation completed!")
