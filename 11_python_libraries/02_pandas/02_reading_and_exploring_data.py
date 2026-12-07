"""
Topic: Reading and Exploring a Dataset
--------------------------------------
What is it?   Loading a CSV file and getting to know the data.
Why need it?  You must UNDERSTAND your data before training any model.
              This step is called EDA (Exploratory Data Analysis).
Real world:   The first 30 minutes of every ML project look like this file.

Run me:  python 02_reading_and_exploring_data.py
"""

from pathlib import Path
import pandas as pd

# Find the datasets folder at the root of the repository
DATASETS = Path(__file__).resolve().parents[2] / "datasets"

df = pd.read_csv(DATASETS / "students.csv")

print("First 5 rows:\n", df.head())
print("\nShape:", df.shape)

print("\nInfo (columns, types, non-null counts):")
df.info()

print("\nStatistics for number columns:\n", df.describe().round(2))

print("\nMissing values per column:\n", df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nUnique cities:", df["city"].unique())
print("\nHow many students per city:\n", df["city"].value_counts())

print("\nPassed vs failed:\n", df["passed"].value_counts())

# Correlation: how strongly do number columns move together? (-1 to 1)
numeric = df.select_dtypes("number")
print("\nCorrelation with final_score:\n",
      numeric.corr()["final_score"].sort_values(ascending=False).round(2))

# Other ways to load data (for reference):
#   pd.read_excel("file.xlsx")       (needs: pip install openpyxl)
#   pd.read_json("file.json")
#   df.to_csv("output.csv", index=False)   <- save a DataFrame
