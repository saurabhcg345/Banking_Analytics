
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
file = BASE / "cleaned_data" / "Loan_Payment_Fact.csv"

df = pd.read_csv(file)

mask = df["EMI_Amount"] < 0
median = df.loc[~mask, "EMI_Amount"].median()

df.loc[mask, "EMI_Amount"] = median

df.to_csv(file, index=False)

print("EMI CORRECTION COMPLETED")
print("Corrected:", mask.sum())
print("Replacement median:", median)
print("Remaining negatives:", (df["EMI_Amount"] < 0).sum())
