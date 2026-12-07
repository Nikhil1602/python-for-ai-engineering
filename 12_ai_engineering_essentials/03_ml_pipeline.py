"""
Topic: Scikit-learn Pipelines
-----------------------------
What is it?   A Pipeline chains preprocessing + model into ONE object.
Why need it?  - No forgetting steps on new data
              - No "data leakage" (test data sneaking into training)
              - Easy to save and reuse
Real world:   This is how real ML models are packaged before deployment.

Run me:  python 03_ml_pipeline.py
"""

from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATASETS = Path(__file__).resolve().parents[1] / "datasets"
df = pd.read_csv(DATASETS / "house_prices.csv")
df = df.dropna(subset=["price"])          # we can't learn from rows with no answer

X = df.drop(columns=["house_id", "price"])
y = df["price"]
numeric_columns = ["area_sqft", "bedrooms", "age_years"]
category_columns = ["location"]

# 1) Preprocessing for each column type
numeric_steps = Pipeline([
    ("fill_missing", SimpleImputer(strategy="median")),
    ("scale", StandardScaler()),
])
category_steps = Pipeline([
    ("fill_missing", SimpleImputer(strategy="most_frequent")),
    ("one_hot", OneHotEncoder(handle_unknown="ignore")),
])
preprocessor = ColumnTransformer([
    ("numbers", numeric_steps, numeric_columns),
    ("categories", category_steps, category_columns),
])

# 2) Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3) Full pipeline = preprocessing + model. Try two models.
for name, model in [("Linear Regression", LinearRegression()),
                    ("Random Forest", RandomForestRegressor(n_estimators=200, random_state=42))]:
    pipeline = Pipeline([("prep", preprocessor), ("model", model)])
    pipeline.fit(X_train, y_train)                 # ALL steps learn from training data only
    predictions = pipeline.predict(X_test)         # ALL steps applied automatically
    print(f"{name:18s} | R²: {r2_score(y_test, predictions):.3f} "
          f"| MAE: {mean_absolute_error(y_test, predictions):,.0f}")

# 4) Predict for a brand-new house (raw data in, prediction out!)
new_house = pd.DataFrame([{"area_sqft": 1500, "bedrooms": 3, "age_years": 5, "location": "suburb"}])
print(f"\nPredicted price for the new house: {pipeline.predict(new_house)[0]:,.0f}")
