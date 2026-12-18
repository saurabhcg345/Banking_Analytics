
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent

file = BASE / "cleaned_data" / "Customer_Master.csv"

df = pd.read_csv(file)

invalid = (
    (df["Credit_Score"] < 300) |
    (df["Credit_Score"] > 900)
)

valid_median = df.loc[~invalid, "Credit_Score"].median()

df.loc[invalid, "Credit_Score"] = valid_median

df.to_csv(file, index=False)

print("CREDIT SCORE CORRECTION COMPLETED")
print(f"Corrected records: {invalid.sum()}")
print(f"Replacement value: {valid_median}")
print(f"Remaining invalid scores: {((df['Credit_Score'] < 300) | (df['Credit_Score'] > 900)).sum()}")
