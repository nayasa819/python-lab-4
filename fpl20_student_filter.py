import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    parts = input().strip().split()
    name = parts[0]
    marks = float(parts[1])
    attendance = float(parts[2])
    records.append({"name": name, "marks": marks, "attendance": attendance})

df = pd.DataFrame(records)

# Filter eligible students: marks >= 60 and attendance >= 75
eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

if eligible.empty:
    print("No Eligible Students")
else:
    # Sort by marks descending, then name alphabetically ascending
    eligible = eligible.sort_values(
        by=["marks", "name"], ascending=[False, True]
    )
    for _, row in eligible.iterrows():
        print(f"{row['name']} {row['marks']:g} {row['attendance']:g}")
    print(f"Total Eligible: {len(eligible)}")