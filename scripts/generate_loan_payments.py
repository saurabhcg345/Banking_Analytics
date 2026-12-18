
import random
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"

LOAN_FILE = DATA_DIR / "Loan_Master.csv"
OUTPUT_FILE = DATA_DIR / "Loan_Payment_Fact.csv"

TOTAL_PAYMENTS = 100000
AS_OF_DATE = pd.Timestamp("2026-12-17")

loans = pd.read_csv(LOAN_FILE)

eligible_loans = loans[
    loans["Status"].isin(["Approved", "Active", "Closed"])
].copy()

payments = []

for i in range(1, TOTAL_PAYMENTS + 1):

    loan = eligible_loans.iloc[
        random.randrange(len(eligible_loans))
    ]

    loan_id = loan["Loan_ID"]
    customer_id = loan["Customer_ID"]

    emi_amount = round(
        float(loan["Loan_Amount"]) /
        int(loan["Tenure_Months"]) * 1.35,
        2
    )

    principal = round(emi_amount * random.uniform(0.65, 0.85), 2)
    interest = round(emi_amount - principal, 2)

    due_date = pd.Timestamp("2022-01-01") + pd.Timedelta(
        days=random.randint(0, 1800)
    )

    status = random.choices(
        ["Paid", "Late", "Missed", "Partially Paid"],
        weights=[70, 15, 10, 5]
    )[0]

    payment_date = None

    if status == "Paid":
        payment_date = due_date + pd.Timedelta(
            days=random.randint(0, 2)
        )
        days_past_due = 0

    elif status == "Late":
        days_past_due = random.randint(1, 90)
        payment_date = due_date + pd.Timedelta(
            days=days_past_due
        )

    elif status == "Missed":
        days_past_due = random.randint(1, 180)
        payment_date = None

    else:
        days_past_due = random.randint(1, 60)
        payment_date = due_date + pd.Timedelta(
            days=days_past_due
        )

    if payment_date is not None and payment_date > AS_OF_DATE:
        payment_date = None
        status = "Missed"
        days_past_due = max(
            1, (AS_OF_DATE - due_date).days
        )

    payments.append({
        "Payment_ID": f"PAY{i:07d}",
        "Loan_ID": loan_id,
        "Customer_ID": customer_id,
        "Due_Date": due_date.date(),
        "Payment_Date": (
            payment_date.date()
            if payment_date is not None
            else None
        ),
        "EMI_Amount": emi_amount,
        "Principal": principal,
        "Interest": interest,
        "Payment_Status": status,
        "Days_Past_Due": days_past_due
    })

df = pd.DataFrame(payments)

# Introduce controlled data-quality issues

missing_payment_date = df.sample(n=100, random_state=10).index
df.loc[missing_payment_date, "Payment_Date"] = None

negative_emi = df.sample(n=20, random_state=20).index
df.loc[negative_emi, "EMI_Amount"] = -500

dirty_status = df.sample(n=50, random_state=30).index
df.loc[dirty_status, "Payment_Status"] = " paid "

df.to_csv(OUTPUT_FILE, index=False)

print("ABC BANK - LOAN PAYMENT DATASET GENERATED")
print("-----------------------------------------")
print(f"Total payments: {len(df):,}")
print(f"Unique loans: {df['Loan_ID'].nunique():,}")
print(f"Invalid loan IDs: {(~df['Loan_ID'].isin(loans['Loan_ID'])).sum()}")
print(f"Invalid customer IDs: {(~df['Customer_ID'].isin(loans['Customer_ID'])).sum()}")
print(f"Saved to: {OUTPUT_FILE}")
print("-----------------------------------------")
print(df.head())
print("-----------------------------------------")
print("Loan payment dataset generation completed!")
