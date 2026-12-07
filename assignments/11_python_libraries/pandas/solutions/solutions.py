"""Solutions: Pandas (Q1-Q9)"""

from pathlib import Path
import pandas as pd

DATASETS = Path(__file__).resolve().parents[4] / "datasets"
df = pd.read_csv(DATASETS / "house_prices.csv")

# Q1
print(df.head(), "\nShape:", df.shape, "\nColumns:", list(df.columns))

# Q2
print("\nMissing values:\n", df.isnull().sum())

# Q3
print("\nMost expensive:\n", df.loc[df["price"].idxmax()])
print("\nCheapest:\n", df.loc[df["price"].idxmin()])

# Q4
print("\nCity center, 4+ bedrooms:\n",
      df[(df["location"] == "city_center") & (df["bedrooms"] > 3)])

# Q5
for col in ["area_sqft", "bedrooms", "age_years"]:
    df[col] = df[col].fillna(df[col].median())
df["location"] = df["location"].fillna(df["location"].mode()[0])
print("\nMissing after cleaning:", int(df.isnull().sum().sum()))

# Q6
df["price_per_sqft"] = (df["price"] / df["area_sqft"]).round(1)
per_location = df.groupby("location")["price_per_sqft"].mean().sort_values(ascending=False)
print("\nAverage price per sqft:\n", per_location.round(1))
print("Highest:", per_location.index[0])

# Q7
df["age_group"] = pd.cut(df["age_years"], bins=[-1, 5, 20, 200], labels=["new", "medium", "old"])
print("\nAverage price by age group:\n",
      df.groupby("age_group", observed=True)["price"].mean().round(0))

# Q8
print("\nBy location & bedrooms:\n",
      df.groupby(["location", "bedrooms"])["price"].agg(["count", "mean"]).round(0))
print("\nPivot:\n",
      pd.pivot_table(df, values="price", index="location", columns="bedrooms", aggfunc="mean").round(0))

# Q9
out = Path(__file__).parent / "house_prices_clean.csv"
df.to_csv(out, index=False)
print("\nSaved:", out.name)
