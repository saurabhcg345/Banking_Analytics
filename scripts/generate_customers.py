
import random
from pathlib import Path

import numpy as np
import pandas as pd
from faker import Faker

# Reproducibility
Faker.seed(42)
random.seed(42)
np.random.seed(42)

fake = Faker("en_IN")
fake.seed_instance(42)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "datasets"
OUTPUT_DIR.mkdir(exist_ok=True)

TOTAL_CUSTOMERS = 50_000

# Indian locations
locations = {
    "Maharashtra": ["Pune", "Mumbai", "Nagpur", "Nashik", "Amravati"],
    "Karnataka": ["Bengaluru", "Mysuru", "Mangaluru"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara"],
    "Delhi": ["New Delhi"],
    "Telangana": ["Hyderabad", "Warangal"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai"],
    "Rajasthan": ["Jaipur", "Udaipur", "Jodhpur"],
    "Uttar Pradesh": ["Lucknow", "Kanpur", "Agra"],
    "West Bengal": ["Kolkata", "Siliguri"],
    "Madhya Pradesh": ["Bhopal", "Indore", "Jabalpur"],
}

occupations = [
    "Salaried", "Business", "Self Employed",
    "Government Employee", "Retired", "Student"
]

segments = ["Mass", "Mass Affluent", "Affluent", "Premium"]

risk_categories = ["Low", "Medium", "High"]

customers = []

for i in range(1, TOTAL_CUSTOMERS + 1):

    state = random.choice(list(locations.keys()))
    city = random.choice(locations[state])

    dob = fake.date_of_birth(
        minimum_age=18,
        maximum_age=75
    )

    customer_since = fake.date_between(
        start_date="-20y",
        end_date="today"
    )

    annual_income = round(
        random.uniform(150000, 3000000), 2
    )

    credit_score = random.randint(300, 900)

    customers.append({
        "Customer_ID": f"CUST{i:06d}",
        "First_Name": fake.first_name(),
        "Last_Name": fake.last_name(),
        "DOB": dob,
        "Gender": random.choice(["Male", "Female"]),
        "City": city,
        "State": state,
        "Occupation": random.choice(occupations),
        "Annual_Income": annual_income,
        "Customer_Since": customer_since,
        "Customer_Segment": random.choice(segments),
        "Risk_Category": random.choice(risk_categories),
        "Credit_Score": credit_score,
    })

df = pd.DataFrame(customers)

# Introduce controlled data-quality issues.
# Keep the original dataset structure unchanged.

# 1. Missing city values
missing_city = df.sample(frac=0.005, random_state=10).index
df.loc[missing_city, "City"] = None

# 2. Inconsistent occupation spelling
dirty_occupation = df.sample(frac=0.005, random_state=20).index
df.loc[dirty_occupation, "Occupation"] = " salaried "

# 3. Missing annual income
missing_income = df.sample(frac=0.003, random_state=30).index
df.loc[missing_income, "Annual_Income"] = np.nan

# 4. Invalid credit scores
invalid_scores = df.sample(frac=0.002, random_state=40).index
df.loc[invalid_scores, "Credit_Score"] = 999

# 5. Duplicate customer records
duplicates = df.sample(n=50, random_state=50)
df = pd.concat([df, duplicates], ignore_index=True)

# Save CSV
output_file = OUTPUT_DIR / "Customer_Master.csv"

df.to_csv(output_file, index=False)

print("ABC BANK - CUSTOMER DATASET GENERATED")
print("--------------------------------------")
print(f"Expected original customers: {TOTAL_CUSTOMERS:,}")
print(f"Records including duplicates: {len(df):,}")
print(f"Columns: {len(df.columns)}")
print(f"Output file: {output_file}")
print("--------------------------------------")
print("Dataset preview:")
print(df.head())
print("--------------------------------------")
print("Customer dataset generation completed!")
