
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent

file = BASE / "cleaned_data" / "Loan_Payment_Fact.csv"

df = pd.read_csv(file)

negative = df[df["EMI_Amount"] < 0]

columns = [
    "Payment_ID",
    "Loan_ID",
    "Customer_ID",
    "EMI_Amount",
    "Payment_Status",
    "Days_Past_Due"
]

print("\nNEGATIVE EMI INVESTIGATION")
print("=" * 60)
print(negative[columns].to_string(index=False))
print("\nTotal affected records:", len(negative))
