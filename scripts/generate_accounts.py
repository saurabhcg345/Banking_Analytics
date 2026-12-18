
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
OUTPUT_FILE = DATA_DIR / "Account_Master.csv"

TOTAL_ACCOUNTS = 70000

customers = pd.read_csv(CUSTOMER_FILE)
branches = pd.read_csv(BRANCH_FILE)

customer_ids = customers["Customer_ID"].dropna().tolist()
branch_ids = branches["Branch_ID"].dropna().tolist()

if not customer_ids or not branch_ids:
    raise ValueError("Customer or branch data is missing.")

account_types = ["Savings", "Current", "Salary", "Fixed Deposit"]
statuses = ["Active", "Inactive", "Dormant", "Closed"]

accounts = []

start_date = pd.Timestamp("2005-01-01")
end_date = pd.Timestamp("2026-12-01")

for i in range(1, TOTAL_ACCOUNTS + 1):

    balance = round(random.uniform(500, 1000000), 2)
    minimum_balance = random.choice([500, 1000, 2000, 5000])

    open_date = start_date + pd.Timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )

    accounts.append({
        "Account_ID": f"ACC{i:07d}",
        "Customer_ID": random.choice(customer_ids),
        "Branch_ID": random.choice(branch_ids),
        "Account_Type": random.choice(account_types),
        "Open_Date": open_date.date(),
        "Balance": balance,
        "Status": random.choice(statuses),
        "Minimum_Balance": minimum_balance
    })

df = pd.DataFrame(accounts)

# Introduce controlled data-quality issues

missing_balance = df.sample(frac=0.003, random_state=10).index
df.loc[missing_balance, "Balance"] = np.nan

negative_balance = df.sample(n=20, random_state=20).index
df.loc[negative_balance, "Balance"] = -500

dirty_status = df.sample(n=30, random_state=30).index
df.loc[dirty_status, "Status"] = " active "

df.to_csv(OUTPUT_FILE, index=False)

print("ABC BANK - ACCOUNT DATASET GENERATED")
print("------------------------------------")
print(f"Total accounts: {len(df):,}")
print(f"Unique customers: {df['Customer_ID'].nunique():,}")
print(f"Invalid customer IDs: {(~df['Customer_ID'].isin(customer_ids)).sum()}")
print(f"Invalid branch IDs: {(~df['Branch_ID'].isin(branch_ids)).sum()}")
print(f"Saved to: {OUTPUT_FILE}")
print("------------------------------------")
print(df.head())
print("------------------------------------")
print("Account dataset generation completed!")
