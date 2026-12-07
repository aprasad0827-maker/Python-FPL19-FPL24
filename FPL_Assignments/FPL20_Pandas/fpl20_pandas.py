
import pandas as pd

n = int(input())
records = []

for i in range(n):
    name, marks, attendance = input().split()
    records.append([name, int(marks), float(attendance)])

df = pd.DataFrame(
    records,
    columns=["Name", "Marks", "Attendance"]
)

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True],
    kind="stable"
)

if len(eligible) == 0:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    for _, row in eligible.iterrows():
        print(f"{row['Name']} {row['Marks']} {row['Attendance']:g}")

print("Total Eligible:", len(eligible))
