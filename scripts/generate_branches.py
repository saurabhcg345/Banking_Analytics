
import random
from pathlib import Path

import pandas as pd
from faker import Faker

Faker.seed(42)
random.seed(42)

fake = Faker("en_IN")
fake.seed_instance(42)

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "datasets"
OUTPUT_DIR.mkdir(exist_ok=True)

TOTAL_BRANCHES = 100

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

regions = {
    "Maharashtra": "West",
    "Karnataka": "South",
    "Gujarat": "West",
    "Delhi": "North",
    "Telangana": "South",
    "Tamil Nadu": "South",
    "Rajasthan": "North",
    "Uttar Pradesh": "North",
    "West Bengal": "East",
    "Madhya Pradesh": "Central",
}

branches = []

for i in range(1, TOTAL_BRANCHES + 1):

    state = random.choice(list(locations.keys()))
    city = random.choice(locations[state])

    branches.append({
        "Branch_ID": f"BR{i:03d}",
        "Branch_Name": f"{city} {fake.last_name()} Branch",
        "City": city,
        "State": state,
        "Region": regions[state],
        "Branch_Manager": fake.name(),
        "Opening_Date": fake.date_between(
            start_date="-30y",
            end_date="today"
        ),
    })

df = pd.DataFrame(branches)

# Introduce a small number of data-quality issues.

missing_manager = df.sample(n=2, random_state=10).index
df.loc[missing_manager, "Branch_Manager"] = None

dirty_region = df.sample(n=2, random_state=20).index
df.loc[dirty_region, "Region"] = " west "

output_file = OUTPUT_DIR / "Branch_Master.csv"

df.to_csv(output_file, index=False)

print("ABC BANK - BRANCH DATASET GENERATED")
print("-----------------------------------")
print(f"Total branches: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Saved to: {output_file}")
print("-----------------------------------")
print(df.head())
print("-----------------------------------")
print("Branch dataset generation completed!")
