import pandas as pd

n = int(input().strip())
rows = []

for _ in range(n):
    parts = input().strip().split()
    category = parts[0]
    raw_val = parts[1]
    val = float("nan") if raw_val == "NA" else float(raw_val)
    rows.append({"category": category, "value": val})

df = pd.DataFrame(rows)

# Count missing values before filling
missing_count = int(df["value"].isna().sum())

# Replace each missing value with the mean of its category
df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))

# Display missing values filled
print(f"Missing values filled: {missing_count}")

# Display final average per category in alphabetical order (2 decimal places)
category_means = df.groupby("category")["value"].mean().sort_index()
for cat, avg in category_means.items():
    print(f"{cat}: {avg:.2f}")

# Save cleaned records to cleaned_data.csv
df.to_csv("cleaned_data.csv", index=False)