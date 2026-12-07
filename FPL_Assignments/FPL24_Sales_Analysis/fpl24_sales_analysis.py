
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

n = int(input())
records = []

for i in range(n):
    product, category, quantity, price = input().split()
    records.append([
        product, category, int(quantity), float(price)
    ])

df = pd.DataFrame(
    records,
    columns=["Product", "Category", "Quantity", "Price"]
)

df["Revenue"] = df["Quantity"] * df["Price"]

total = df["Revenue"].sum()

product_revenue = df.groupby("Product")["Revenue"].sum()
highest = product_revenue.max()

top_product = sorted(
    product_revenue[product_revenue == highest].index
)[0]

category_summary = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_index()
)

output_file = Path(__file__).with_name("category_report.csv")
category_summary.to_csv(output_file, float_format="%.2f")

chart_data = category_summary.reset_index()

plt.figure(figsize=(8, 5))
sns.barplot(
    data=chart_data,
    x="Category",
    y="Revenue",
    hue="Category",
    order=chart_data["Category"].tolist(),
    hue_order=chart_data["Category"].tolist(),
    dodge=False,
    legend=False
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(Path(__file__).with_name("category_sales.png"))
plt.close()

print(f"Total Revenue: {total:.2f}")
print(f"Top Product: {top_product} {highest:.2f}")
print("Category Revenue:")

for category, revenue in category_summary.items():
    print(f"{category}: {revenue:.2f}")
