"""
Topic: Data Preprocessing for Machine Learning
----------------------------------------------
What is it?   Turning raw data into clean NUMBERS that a model can learn from.
Why need it?  Models can't read text, can't handle missing values, and get confused
              when one feature is 1000x bigger than another.
Real world:   Every ML pipeline has these steps before training.

The usual steps:
    1. Handle missing values   (SimpleImputer)
    2. Encode categories       (OneHotEncoder)  "rural" -> [0, 0, 1]
    3. Scale numbers           (StandardScaler) -> mean 0, std 1
    4. Split train / test      (train_test_split)

Run me:  python 02_data_preprocessing.py
"""

from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, MinMaxScaler

DATASETS = Path(__file__).resolve().parents[1] / "datasets"
df = pd.read_csv(DATASETS / "house_prices.csv")

X = df.drop(columns=["house_id", "price"])   # inputs (drop the ID - it has no meaning)
y = df["price"]                               # what we predict

numeric_columns = ["area_sqft", "bedrooms", "age_years"]
category_columns = ["location"]

# ALWAYS split before fitting preprocessors, so the test set stays truly "unseen".
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ---- Step 1: fill missing values ----
num_imputer = SimpleImputer(strategy="median")
cat_imputer = SimpleImputer(strategy="most_frequent")

X_train_num = num_imputer.fit_transform(X_train[numeric_columns])   # learn medians on TRAIN
X_test_num = num_imputer.transform(X_test[numeric_columns])          # reuse them on TEST
X_train_cat = cat_imputer.fit_transform(X_train[category_columns])
X_test_cat = cat_imputer.transform(X_test[category_columns])
print("Medians learned from training data:", num_imputer.statistics_)

# ---- Step 2: one-hot encode the categories ----
encoder = OneHotEncoder(handle_unknown="ignore")
X_train_cat = encoder.fit_transform(X_train_cat).toarray()
print("Categories found:", encoder.categories_[0])
print("Example encoding of first 3 rows:\n", X_train_cat[:3])

# ---- Step 3: scale the numbers ----
scaler = StandardScaler()
X_train_num = scaler.fit_transform(X_train_num)
print("\nScaled numbers (first 3 rows):\n", X_train_num[:3].round(2))
print("Mean after scaling ≈ 0:", X_train_num.mean(axis=0).round(2))

# MinMaxScaler squeezes values into 0..1 instead
print("\nMinMax scaled area:", MinMaxScaler().fit_transform(X_train[["area_sqft"]].dropna())[:3].ravel().round(2))

print("\nThis works, but it's a lot of steps to repeat on the test set...")
print("The next file (03_ml_pipeline.py) does all of this in ONE object.")
