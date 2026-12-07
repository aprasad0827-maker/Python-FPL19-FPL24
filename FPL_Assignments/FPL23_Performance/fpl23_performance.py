
import pandas as pd
from pathlib import Path

n = int(input())
records = []

for i in range(n):
    data = input().split()
    name = data[0]
    m1, m2, m3 = map(int, data[1:4])
    attendance = float(data[4])
    records.append([name, m1, m2, m3, attendance])

df = pd.DataFrame(
    records,
    columns=["Name", "Mark1", "Mark2", "Mark3", "Attendance"]
)

df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

df["Result"] = (
    (df[["Mark1", "Mark2", "Mark3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

class_average = df["Average"].mean()
top_index = df["Average"].idxmax()
topper = df.loc[top_index, "Name"]
pass_count = (df["Result"] == "Pass").sum()
failed = df[df["Result"] == "Fail"]["Name"].tolist()

output_file = Path(__file__).with_name("student_report.csv")
df.to_csv(output_file, index=False)

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper} {df.loc[top_index, 'Average']:.2f}")
print("Pass Count:", pass_count)
print("Failed Students:", ", ".join(failed) if failed else "None")

