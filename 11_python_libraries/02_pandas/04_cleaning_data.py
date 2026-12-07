"""
Topic: Cleaning Data with Pandas
--------------------------------
What is it?   Fixing missing values, duplicates and wrong types.
Why need it?  "Garbage in, garbage out" - models trained on messy data give bad results.
Real world:   Data cleaning is often 60-80% of a data/ML engineer's time!

Run me:  python 04_cleaning_data.py
"""

from pathlib import Path
import pandas as pd

DATASETS = Path(__file__).resolve().parents[2] / "datasets"
df = pd.read_csv(DATASETS / "students.csv")
print("Before cleaning:", df.shape)
print("Missing values:\n", df.isnull().sum())

# 1) Remove duplicate rows
df = df.drop_duplicates()
print("\nAfter dropping duplicates:", df.shape)

# 2) Fill missing NUMBERS with the column median (robust to outliers)
for column in ["study_hours", "attendance", "previous_score"]:
    median_value = df[column].median()
    df[column] = df[column].fillna(median_value)
    print(f"Filled missing {column} with median {median_value}")

# 3) Fill missing TEXT with the most common value (the "mode")
most_common_city = df["city"].mode()[0]
df["city"] = df["city"].fillna(most_common_city)
print("Filled missing city with:", most_common_city)

# Another option: just drop rows with missing values ->  df.dropna()

print("\nMissing values after cleaning:\n", df.isnull().sum())

# 4) Rename columns
df = df.rename(columns={"final_score": "score"})

# 5) Change data types
df["attendance"] = df["attendance"].astype(int)

# 6) Convert yes/no text into 1/0 numbers (models need numbers!)
df["passed"] = df["passed"].map({"yes": 1, "no": 0})

# 7) Clean text columns
df["name"] = df["name"].str.strip().str.title()

# 8) Create a new feature from existing ones ("feature engineering")
df["study_per_attendance"] = (df["study_hours"] / df["attendance"] * 100).round(2)

# 9) apply() a custom function to a column
def score_to_grade(score):
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "F"

df["grade"] = df["score"].apply(score_to_grade)

print("\nCleaned data:\n", df.head(10))

# 10) Save the clean data
output = Path(__file__).parent / "students_clean.csv"
df.to_csv(output, index=False)
print("\nSaved to", output.name)
