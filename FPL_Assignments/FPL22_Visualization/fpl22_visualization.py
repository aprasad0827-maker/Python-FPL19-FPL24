
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

n = int(input())
records = []

for i in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=["Label", "Sales"])

folder = Path(__file__).parent

# Line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(folder / "sales_line.png")
plt.close()

# Bar chart
plt.figure(figsize=(8, 5))
sns.barplot(
    data=df,
    x="Label",
    y="Sales",
    hue="Label",
    order=df["Label"].tolist(),
    hue_order=df["Label"].tolist(),
    dodge=False,
    legend=False
)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(folder / "sales_bar.png")
plt.close()

top = df["Sales"].idxmax()

print(f"Total Sales: {df['Sales'].sum():.2f}")
print(f"Highest Sales: {df.loc[top, 'Label']} {df.loc[top, 'Sales']:.2f}")
