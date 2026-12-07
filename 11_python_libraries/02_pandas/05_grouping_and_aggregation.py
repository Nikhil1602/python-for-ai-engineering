"""
Topic: Grouping and Aggregation
-------------------------------
What is it?   Split data into groups and calculate a summary for each group.
Why need it?  To compare categories: "average score per city", "sales per month".
Real world:   Business dashboards, feature engineering, checking class balance.

Run me:  python 05_grouping_and_aggregation.py
"""

from pathlib import Path
import pandas as pd

DATASETS = Path(__file__).resolve().parents[2] / "datasets"
df = pd.read_csv(DATASETS / "students.csv").drop_duplicates()

# 1) Average score per city
print("Average score per city:\n", df.groupby("city")["final_score"].mean().round(1))

# 2) Several statistics at once
summary = df.groupby("city")["final_score"].agg(["count", "mean", "min", "max"]).round(1)
print("\nSummary per city:\n", summary)

# 3) Group by two columns
print("\nAverage score by city and gender:\n",
      df.groupby(["city", "gender"])["final_score"].mean().round(1))

# 4) Different statistics for different columns
print("\nCustom aggregation:\n",
      df.groupby("passed").agg(avg_hours=("study_hours", "mean"),
                               avg_attendance=("attendance", "mean"),
                               students=("name", "count")).round(1))

# 5) Pivot table (like Excel)
pivot = pd.pivot_table(df, values="final_score", index="city",
                       columns="gender", aggfunc="mean").round(1)
print("\nPivot table:\n", pivot)

# 6) Merge (join) two tables on a common column
city_info = pd.DataFrame({
    "city": ["Pune", "Delhi", "Mumbai", "Bengaluru"],
    "state": ["Maharashtra", "Delhi", "Maharashtra", "Karnataka"],
})
merged = df.merge(city_info, on="city", how="left")
print("\nMerged with state info:\n", merged[["name", "city", "state"]].head())
