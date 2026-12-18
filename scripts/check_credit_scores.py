
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent

file = BASE / "cleaned_data" / "Customer_Master.csv"
report = BASE / "documentation" / "Invalid_Credit_Scores.csv"

df = pd.read_csv(file)

invalid = df[
    (df["Credit_Score"] < 300) |
    (df["Credit_Score"] > 900)
]

invalid.to_csv(report, index=False)

print("CREDIT SCORE INVESTIGATION")
print("--------------------------")
print(f"Total customers: {len(df):,}")
print(f"Invalid credit scores: {len(invalid):,}")
print(f"Report saved: {report}")
