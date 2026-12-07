"""
Project 5: Student Result Predictor - solution
Run:  python main.py
"""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HERE = Path(__file__).parent
DATASET = HERE.resolve().parents[3] / "datasets" / "students.csv"
MODEL_FILE = HERE / "score_model.joblib"

NUMERIC = ["study_hours", "attendance", "previous_score"]
CATEGORICAL = ["city"]


def load_and_explore():
    df = pd.read_csv(DATASET)
    print("Shape:", df.shape)
    print("Missing values:\n", df.isnull().sum()[df.isnull().sum() > 0])
    print("Duplicates:", df.duplicated().sum())
    print(df.describe().round(1))
    return df.drop_duplicates()


def visualise(df):
    plt.scatter(df["study_hours"], df["final_score"], alpha=0.7)
    plt.title("Study hours vs final score")
    plt.xlabel("Study hours"); plt.ylabel("Final score")
    plt.savefig(HERE / "study_vs_score.png")
    plt.close()
    print("Chart saved: study_vs_score.png")


def build_pipeline(model):
    prep = ColumnTransformer([
        ("num", Pipeline([("impute", SimpleImputer(strategy="median")),
                          ("scale", StandardScaler())]), NUMERIC),
        ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                          ("onehot", OneHotEncoder(handle_unknown="ignore"))]), CATEGORICAL),
    ])
    return Pipeline([("prep", prep), ("model", model)])


def train_and_compare(df):
    X, y = df[NUMERIC + CATEGORICAL], df["final_score"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    candidates = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42),
    }
    best_name, best_pipeline, best_cv = None, None, float("-inf")
    for name, model in candidates.items():
        pipeline = build_pipeline(model)
        pipeline.fit(X_train, y_train)
        pred = pipeline.predict(X_test)
        cv = cross_val_score(build_pipeline(model), X, y, cv=5, scoring="r2").mean()
        print(f"{name:18s} | test MAE {mean_absolute_error(y_test, pred):5.2f} "
              f"| test R² {r2_score(y_test, pred):.3f} | CV R² {cv:.3f}")
        if cv > best_cv:
            best_name, best_pipeline, best_cv = name, pipeline, cv

    best_pipeline.fit(X, y)              # retrain the winner on ALL the data
    joblib.dump(best_pipeline, MODEL_FILE)
    print(f"Best model: {best_name} -> saved to {MODEL_FILE.name}")


def predict_score(hours, attendance, previous, city):
    model = joblib.load(MODEL_FILE)
    row = pd.DataFrame([{"study_hours": hours, "attendance": attendance,
                         "previous_score": previous, "city": city}])
    return round(float(model.predict(row)[0]), 1)


def main():
    df = load_and_explore()
    visualise(df)
    train_and_compare(df)

    print("\nExample predictions:")
    print("  8 hrs, 95% attendance, prev 85, Pune  ->", predict_score(8, 95, 85, "Pune"))
    print("  2 hrs, 60% attendance, prev 50, Delhi ->", predict_score(2, 60, 50, "Delhi"))


if __name__ == "__main__":
    main()
