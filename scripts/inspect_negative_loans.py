
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent

file = BASE / "cleaned_data" / "Loan_Master.csv"

df = pd.read_csv(file)

negative = df[df["Outstanding_Amount"] < 0]

columns = [
    "Loan_ID",
    "Customer_ID",
    "Loan_Type",
    "Loan_Amount",
    "Status",
    "Outstanding_Amount"
]

print("\nNEGATIVE LOAN OUTSTANDING INVESTIGATION")
print("=" * 60)
print(negative[columns].to_string(index=False))
print("\nTotal affected records:", len(negative))
