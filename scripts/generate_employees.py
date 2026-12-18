
import random
from pathlib import Path

import pandas as pd
from faker import Faker

Faker.seed(42)
random.seed(42)

fake = Faker("en_IN")
fake.seed_instance(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"

BRANCH_FILE = DATA_DIR / "Branch_Master.csv"
OUTPUT_FILE = DATA_DIR / "Employee_Master.csv"

TOTAL_EMPLOYEES = 1000

# Read existing branches
branches = pd.read_csv(BRANCH_FILE)

branch_ids = branches["Branch_ID"].dropna().tolist()

if not branch_ids:
    raise ValueError("No valid branches found. Generate Branch_Master first.")

departments = [
    "Retail Banking",
    "Loans",
    "Customer Service",
    "Operations",
    "Finance",
    "Risk Management",
    "Human Resources",
    "IT"
]

designations = [
    "Branch Manager",
    "Assistant Manager",
    "Relationship Manager",
    "Loan Officer",
    "Customer Service Executive",
    "Bank Officer",
    "Cashier",
    "Operations Executive",
    "Analyst"
]

employees = []

for i in range(1, TOTAL_EMPLOYEES + 1):

    employees.append({
        "Employee_ID": f"EMP{i:05d}",
        "Employee_Name": fake.name(),
        "Branch_ID": random.choice(branch_ids),
        "Department": random.choice(departments),
        "Designation": random.choice(designations)
    })

df = pd.DataFrame(employees)

# Introduce controlled data-quality issues

missing_department = df.sample(n=5, random_state=10).index
df.loc[missing_department, "Department"] = None

dirty_designation = df.sample(n=5, random_state=20).index
df.loc[dirty_designation, "Designation"] = " manager "

df.to_csv(OUTPUT_FILE, index=False)

print("ABC BANK - EMPLOYEE DATASET GENERATED")
print("-------------------------------------")
print(f"Total employees: {len(df):,}")
print(f"Unique branches used: {df['Branch_ID'].nunique()}")
print(f"Invalid branch IDs: {(~df['Branch_ID'].isin(branch_ids)).sum()}")
print(f"Saved to: {OUTPUT_FILE}")
print("-------------------------------------")
print(df.head())
print("-------------------------------------")
print("Employee dataset generation completed!")
