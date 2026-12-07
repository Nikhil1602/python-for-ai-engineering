"""
Topic: Working with Datasets
----------------------------
What is it?   Where datasets come from and how to get them into Python.
Why need it?  No data = no AI. Knowing your data sources saves hours.
Real world:   Kaggle CSVs, scikit-learn's toy datasets, Hugging Face datasets, APIs, databases.

Run me:  python 01_working_with_datasets.py
"""

from pathlib import Path
import pandas as pd
from sklearn.datasets import load_iris, load_wine

DATASETS = Path(__file__).resolve().parents[1] / "datasets"

# ---- Source 1: your own CSV file ----
houses = pd.read_csv(DATASETS / "house_prices.csv")
print("House prices dataset:", houses.shape)
print(houses.head(3), "\n")

# ---- Source 2: scikit-learn built-in datasets (no download needed) ----
wine = load_wine(as_frame=True)         # as_frame=True -> get a pandas DataFrame
wine_df = wine.frame
print("Wine dataset:", wine_df.shape)
print("Target classes:", list(wine.target_names), "\n")

# ---- Source 3: a dataset from a URL (needs internet) ----
#   df = pd.read_csv("https://some-website.com/data.csv")

# ---- Source 4: Hugging Face datasets (pip install datasets) ----
#   from datasets import load_dataset
#   reviews = load_dataset("imdb")

# ---- Key vocabulary ----
# Features (X) -> the inputs (columns used to make a prediction)
# Target (y)   -> what we want to predict
iris = load_iris(as_frame=True)
X = iris.data
y = iris.target
print("Features (X) columns:", list(X.columns))
print("Target (y) name:", y.name)

# ---- Always check these before training ----
print("\nClass balance (are labels evenly spread?):")
print(y.value_counts())

print("\nMissing values in house data:")
print(houses.isnull().sum())

print("\nColumn types in house data:")
print(houses.dtypes)
