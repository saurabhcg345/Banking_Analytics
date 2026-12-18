
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CLEAN = BASE / "cleaned_data"

files = list(CLEAN.glob("*.csv"))

print("\nCLEANED DATA VALIDATION")
print("=" * 55)

for file in files:
    df = pd.read_csv(file)

    print(f"\n{file.name}")
    print(f"Records: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print(f"Missing cells: {df.isna().sum().sum():,}")

print("\nVALIDATION COMPLETED")
