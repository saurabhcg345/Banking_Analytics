
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
file = BASE / "cleaned_data" / "Transaction_Fact.csv"

df = pd.read_csv(file)

mask = df["Amount"] < 0
median = df.loc[~mask, "Amount"].median()

df.loc[mask, "Amount"] = median

df.to_csv(file, index=False)

print("TRANSACTION CORRECTION COMPLETED")
print("Corrected:", mask.sum())
print("Replacement median:", median)
print("Remaining negatives:", (df["Amount"] < 0).sum())
