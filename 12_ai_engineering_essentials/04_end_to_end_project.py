"""
Topic: End-to-End Mini ML Project
---------------------------------
What is it?   The full journey: data -> clean -> train -> evaluate -> save -> load -> predict.
Why need it?  This is the shape of almost every ML project you'll ever build.
Real world:   Exactly what happens before a model is put behind an API.

Goal: predict whether a student will PASS, from their study habits.

Run me:  python 04_end_to_end_project.py
"""

from pathlib import Path
import joblib                      # installed together with scikit-learn
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HERE = Path(__file__).parent
DATASETS = HERE.parent / "datasets"
MODEL_PATH = HERE / "student_pass_model.joblib"

# ---------------- 1. Load ----------------
df = pd.read_csv(DATASETS / "students.csv")
print("Step 1 - Loaded:", df.shape)

# ---------------- 2. Clean ----------------
df = df.drop_duplicates()
df["passed"] = df["passed"].map({"yes": 1, "no": 0})
print("Step 2 - Cleaned:", df.shape)

# ---------------- 3. Choose features and target ----------------
# NOTE: we do NOT use final_score as a feature - it directly decides "passed"
# (that would be cheating, called "target leakage").
features = ["study_hours", "attendance", "previous_score", "city"]
X = df[features]
y = df["passed"]

# ---------------- 4. Split ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# ---------------- 5. Build the pipeline ----------------
preprocessor = ColumnTransformer([
    ("numbers", Pipeline([("fill", SimpleImputer(strategy="median")),
                          ("scale", StandardScaler())]),
     ["study_hours", "attendance", "previous_score"]),
    ("categories", Pipeline([("fill", SimpleImputer(strategy="most_frequent")),
                             ("one_hot", OneHotEncoder(handle_unknown="ignore"))]),
     ["city"]),
])
model = Pipeline([("prep", preprocessor), ("classifier", LogisticRegression())])

# ---------------- 6. Train ----------------
model.fit(X_train, y_train)
print("Step 6 - Model trained.")

# ---------------- 7. Evaluate ----------------
predictions = model.predict(X_test)
print(f"Step 7 - Test accuracy: {accuracy_score(y_test, predictions):.2%}")
print(classification_report(y_test, predictions, target_names=["fail", "pass"], zero_division=0))
print("(Small dataset = noisy results. Real projects use thousands of rows.)")

# ---------------- 8. Save the trained model ----------------
joblib.dump(model, MODEL_PATH)
print("Step 8 - Saved model to", MODEL_PATH.name)

# ---------------- 9. Load it again (e.g. inside a web app) and predict ----------------
loaded_model = joblib.load(MODEL_PATH)
new_students = pd.DataFrame([
    {"study_hours": 8.5, "attendance": 95, "previous_score": 85, "city": "Pune"},
    {"study_hours": 1.5, "attendance": 60, "previous_score": 45, "city": "Delhi"},
])
for row, pred, prob in zip(new_students.to_dict("records"),
                           loaded_model.predict(new_students),
                           loaded_model.predict_proba(new_students)[:, 1]):
    print(f"Step 9 - {row} -> {'PASS' if pred else 'FAIL'} (pass probability {prob:.0%})")
