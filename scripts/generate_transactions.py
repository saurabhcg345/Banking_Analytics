
import random
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

rng = np.random.default_rng(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"

ACCOUNT_FILE = DATA_DIR / "Account_Master.csv"
BRANCH_FILE = DATA_DIR / "Branch_Master.csv"
OUTPUT_FILE = DATA_DIR / "Transaction_Fact.csv"

TOTAL_TRANSACTIONS = 1_000_000
AS_OF_DATE = pd.Timestamp("2026-12-17")

# Load existing data
accounts = pd.read_csv(ACCOUNT_FILE)
branches = pd.read_csv(BRANCH_FILE)

if accounts.empty or branches.empty:
    raise ValueError("Account or branch dataset is empty.")

# Add branch city to account records
account_data = accounts.merge(
    branches[["Branch_ID", "City"]],
    on="Branch_ID",
    how="left"
)

if account_data["City"].isna().any():
    raise ValueError("Some accounts have invalid branch references.")

# Randomly select existing accounts.
# Customer_ID is taken from the same account row,
# ensuring the account owner and transaction customer match.

selected_indices = rng.integers(
    0, len(account_data), size=TOTAL_TRANSACTIONS
)

selected_accounts = account_data.iloc[selected_indices].reset_index(drop=True)

transaction_types = [
    "Credit",
    "Debit",
    "Transfer",
    "Cash Withdrawal",
    "Cash Deposit"
]

channels = [
    "ATM",
    "Branch",
    "Mobile App",
    "Internet Banking",
    "UPI",
    "POS"
]

merchant_categories = [
    "Groceries",
    "Shopping",
    "Fuel",
    "Restaurants",
    "Travel",
    "Healthcare",
    "Utilities",
    "Entertainment",
    "Education",
    "Other"
]

# Generate transaction dates and times
start_date = pd.Timestamp("2024-01-01")
date_range_seconds = int(
    (AS_OF_DATE - start_date).total_seconds()
)

random_seconds = rng.integers(
    0, date_range_seconds, size=TOTAL_TRANSACTIONS
)

transaction_dates = start_date + pd.to_timedelta(
    random_seconds, unit="s"
)

# Generate transaction amounts
amounts = np.round(
    rng.uniform(100, 200000, size=TOTAL_TRANSACTIONS),
    2
)

df = pd.DataFrame({
    "Transaction_ID": [
        f"TXN{i:09d}"
        for i in range(1, TOTAL_TRANSACTIONS + 1)
    ],
    "Account_ID": selected_accounts["Account_ID"].to_numpy(),
    "Customer_ID": selected_accounts["Customer_ID"].to_numpy(),
    "Transaction_Date": transaction_dates,
    "Transaction_Type": rng.choice(
        transaction_types, size=TOTAL_TRANSACTIONS
    ),
    "Channel": rng.choice(
        channels, size=TOTAL_TRANSACTIONS
    ),
    "Amount": amounts,
    "Merchant_Category": rng.choice(
        merchant_categories, size=TOTAL_TRANSACTIONS
    ),
    "City": selected_accounts["City"].to_numpy(),
    "Status": rng.choice(
        ["Success", "Failed", "Pending"],
        size=TOTAL_TRANSACTIONS,
        p=[0.94, 0.04, 0.02]
    )
})

# Introduce controlled data-quality issues

# 1. Missing merchant categories
missing_merchant = rng.choice(
    len(df), size=1000, replace=False
)
df.loc[missing_merchant, "Merchant_Category"] = None

# 2. Negative transaction amounts
negative_amounts = rng.choice(
    len(df), size=100, replace=False
)
df.loc[negative_amounts, "Amount"] = -500

# 3. Inconsistent channel values
dirty_channels = rng.choice(
    len(df), size=500, replace=False
)
df.loc[dirty_channels, "Channel"] = " upi "

# 4. Duplicate transaction records
duplicates = df.sample(n=100, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# Save CSV
df.to_csv(OUTPUT_FILE, index=False)

print("ABC BANK - TRANSACTION DATASET GENERATED")
print("----------------------------------------")
print(f"Total records including duplicates: {len(df):,}")
print(f"Unique transaction IDs: {df['Transaction_ID'].nunique():,}")
print(f"Invalid account IDs: {(~df['Account_ID'].isin(accounts['Account_ID'])).sum()}")
print(f"Invalid customer IDs: {(~df['Customer_ID'].isin(accounts['Customer_ID'])).sum()}")
print(f"Saved to: {OUTPUT_FILE}")
print("----------------------------------------")
print(df.head())
print("----------------------------------------")
print("Transaction dataset generation completed!")
