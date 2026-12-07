"""Solutions: Scikit-learn (Q1-Q8)"""

from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, mean_absolute_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

HERE = Path(__file__).parent
DATASETS = Path(__file__).resolve().parents[4] / "datasets"

# Q1
wine = load_wine()
X, y = wine.data, wine.target
print(f"Samples: {X.shape[0]}, features: {X.shape[1]}, classes: {len(wine.target_names)}")

# Q2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print("Train:", len(X_train), "Test:", len(X_test))

# Q3
tree = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
print(f"Decision tree accuracy: {accuracy_score(y_test, tree.predict(X_test)):.2%}")

# Q4
models = {
    "Logistic Regression": LogisticRegression(max_iter=5000),
    "KNN": KNeighborsClassifier(),
    "Random Forest": RandomForestClassifier(random_state=42),
}
for name, model in models.items():
    model.fit(X_train, y_train)
    print(f"{name:20s}: {accuracy_score(y_test, model.predict(X_test)):.2%}")

# Q5
scaled_knn = Pipeline([("scale", StandardScaler()), ("knn", KNeighborsClassifier())])
scaled_knn.fit(X_train, y_train)
print(f"KNN with scaling: {accuracy_score(y_test, scaled_knn.predict(X_test)):.2%}")
# Yes - KNN measures DISTANCES. Without scaling, big-valued features (like proline,
# in the hundreds) dominate small ones (like hue, around 1). Scaling makes them fair.

# Q6
scores = cross_val_score(RandomForestClassifier(random_state=42), X, y, cv=5)
print(f"Random Forest CV: {scores.mean():.3f} (+/- {scores.std():.3f})")

# Q7
df = pd.read_csv(DATASETS / "house_prices.csv")
Xh = df.drop(columns=["house_id", "price"])
yh = df["price"]
num_cols = ["area_sqft", "bedrooms", "age_years"]
cat_cols = ["location"]

prep = ColumnTransformer([
    ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), num_cols),
    ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                      ("onehot", OneHotEncoder(handle_unknown="ignore"))]), cat_cols),
])
house_model = Pipeline([("prep", prep), ("rf", RandomForestRegressor(n_estimators=300, random_state=42))])

Xh_train, Xh_test, yh_train, yh_test = train_test_split(Xh, yh, test_size=0.2, random_state=42)
house_model.fit(Xh_train, yh_train)
pred = house_model.predict(Xh_test)
print(f"\nHouse model R²: {r2_score(yh_test, pred):.3f}, MAE: {mean_absolute_error(yh_test, pred):,.0f}")

model_file = HERE / "house_model.joblib"
joblib.dump(house_model, model_file)
loaded = joblib.load(model_file)
new_house = pd.DataFrame([{"area_sqft": 2000, "bedrooms": 3, "age_years": 2, "location": "city_center"}])
print(f"Predicted price: {loaded.predict(new_house)[0]:,.0f}")

# Q8
feature_names = house_model.named_steps["prep"].get_feature_names_out()
importances = house_model.named_steps["rf"].feature_importances_
ranking = sorted(zip(feature_names, importances), key=lambda pair: pair[1], reverse=True)
print("\nFeature importances:")
for name, importance in ranking:
    print(f"  {name:28s} {importance:.3f}")
