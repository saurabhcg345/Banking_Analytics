
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
file = BASE / "cleaned_data" / "Account_Master.csv"

df = pd.read_csv(file)

mask = df["Balance"] < 0

print("NEGATIVE ACCOUNT BALANCE REVIEW")
print("Affected records:", mask.sum())

print(df.loc[mask, [
    "Account_ID",
    "Customer_ID",
    "Account_Type",
    "Balance",
    "Status"
]].to_string(index=False))

print("\nNo values changed. Business review required.")
