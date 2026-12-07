"""
Topic: Pandas Series and DataFrames
-----------------------------------
What is it?   Pandas = Excel inside Python.
              Series    -> one column of data
              DataFrame -> a whole table (rows and columns)
Why need it?  Almost every ML project starts by loading and exploring data with pandas.
Real world:   df = pd.read_csv("data.csv")  -> clean -> train a model.

Install: pip install pandas
Run me:  python 01_series_and_dataframes.py
"""

import pandas as pd     # "pd" is the standard nickname

# 1) A Series: a single column with an index
ages = pd.Series([22, 25, 30], index=["Asha", "Ravi", "Meera"])
print("Series:\n", ages)
print("Ravi's age:", ages["Ravi"])
print("Average age:", ages.mean())

# 2) A DataFrame from a dictionary (each key becomes a column)
data = {
    "name": ["Asha", "Ravi", "Meera", "John"],
    "age": [22, 25, 30, 28],
    "city": ["Pune", "Delhi", "Pune", "Mumbai"],
    "salary": [50000, 62000, 75000, 58000],
}
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)

# 3) Quick look at the data
print("\nShape (rows, columns):", df.shape)
print("Columns:", list(df.columns))
print("\nFirst 2 rows:\n", df.head(2))
print("\nData types:\n", df.dtypes)
print("\nSummary statistics:\n", df.describe())

# 4) Select columns
print("\nNames column:\n", df["name"])
print("\nName and salary:\n", df[["name", "salary"]])

# 5) Select rows
print("\nRow at position 0 (iloc):\n", df.iloc[0])
print("\nRows 1 to 2:\n", df.iloc[1:3])

# 6) Add a new column
df["salary_in_lakhs"] = df["salary"] / 100000
print("\nWith new column:\n", df)
