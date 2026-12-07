"""
Topic: Filtering, Sorting and Selecting with Pandas
---------------------------------------------------
What is it?   Getting only the rows you want, in the order you want.
Why need it?  To answer questions about your data and to prepare subsets.
Real world:   "Show me all customers from Pune who spent more than 10,000."

Run me:  python 03_filtering_and_sorting.py
"""

from pathlib import Path
import pandas as pd

DATASETS = Path(__file__).resolve().parents[2] / "datasets"
df = pd.read_csv(DATASETS / "students.csv")

# 1) Filter with a condition
high_scores = df[df["final_score"] >= 80]
print("Students scoring 80+:\n", high_scores[["name", "final_score"]])

# 2) Several conditions: & (and), | (or). Use brackets around each condition!
pune_and_good = df[(df["city"] == "Pune") & (df["final_score"] > 60)]
print("\nPune students above 60:\n", pune_and_good[["name", "city", "final_score"]])

# 3) isin(): match any value in a list
metro = df[df["city"].isin(["Mumbai", "Delhi"])]
print("\nMumbai or Delhi students:", len(metro))

# 4) loc: select rows by condition AND columns by name
print("\nloc example:\n", df.loc[df["study_hours"] > 8, ["name", "study_hours"]])

# 5) Sort
top5 = df.sort_values("final_score", ascending=False).head(5)
print("\nTop 5 students:\n", top5[["name", "final_score"]])

by_city_then_score = df.sort_values(["city", "final_score"], ascending=[True, False])
print("\nSorted by city, then score:\n", by_city_then_score[["city", "name", "final_score"]].head(8))

# 6) Text filters with .str
names_with_a = df[df["name"].str.startswith("A")]
print("\nNames starting with A:", list(names_with_a["name"]))
