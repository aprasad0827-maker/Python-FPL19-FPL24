
import pandas as pd
from pathlib import Path

n = int(input())
records = []

for i in range(n):
    category, value = input().split()

    if value == "NA":
        value = None
    else:
        value = float(value)

    records.append([category, value])

df = pd.DataFrame(records, columns=["category", "value"])

missing = df["value"].isna().sum()

means = df.groupby("category")["value"].transform("mean")
df["value"] = df["value"].fillna(means)

summary = df.groupby("category")["value"].mean().sort_index()

output_file = Path(__file__).with_name("cleaned_data.csv")
df.to_csv(output_file, index=False)

print("Missing Values Filled:", missing)
print("Category Averages:")

for category, average in summary.items():
    print(f"{category}: {average:.2f}")
