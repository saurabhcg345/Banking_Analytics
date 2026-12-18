
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
file = BASE / "cleaned_data" / "Loan_Master.csv"

df = pd.read_csv(file)

mask = df["Outstanding_Amount"] < 0

# Rejected, Pending and Closed loans should have zero outstanding.
df.loc[mask, "Outstanding_Amount"] = 0

df.to_csv(file, index=False)

print("LOAN CORRECTION COMPLETED")
print("Corrected:", mask.sum())
print("Remaining negatives:", (df["Outstanding_Amount"] < 0).sum())
