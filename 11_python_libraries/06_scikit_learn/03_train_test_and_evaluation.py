"""
Topic: Train/Test Split and Evaluating Models
---------------------------------------------
What is it?   Checking a model on data it has NEVER seen.
Why need it?  A model that only memorises its training data is useless in real life.
Real world:   Every serious ML project reports test-set metrics and uses cross-validation.

Run me:  python 03_train_test_and_evaluation.py
"""

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

X, y = load_diabetes(return_X_y=True)     # predict disease progression (a number)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Regression metrics
#   MAE  -> average size of the error (same unit as y). Lower is better.
#   RMSE -> like MAE but punishes big errors more. Lower is better.
#   R²   -> 1.0 is perfect. Higher is better.
for name, model in [("Linear Regression", LinearRegression()),
                    ("Deep Decision Tree", DecisionTreeRegressor(random_state=0))]:
    model.fit(X_train, y_train)
    train_r2 = r2_score(y_train, model.predict(X_train))
    test_pred = model.predict(X_test)
    print(f"\n{name}")
    print(f"  Train R²: {train_r2:.3f}")
    print(f"  Test  R²: {r2_score(y_test, test_pred):.3f}")
    print(f"  Test MAE: {mean_absolute_error(y_test, test_pred):.1f}")
    print(f"  Test RMSE: {mean_squared_error(y_test, test_pred) ** 0.5:.1f}")

print("\nNotice: the decision tree is PERFECT on training data but bad on test data.")
print("That's OVERFITTING - it memorised instead of learning general patterns.")

# Cross-validation: split the data 5 different ways and average the scores
scores = cross_val_score(LinearRegression(), X, y, cv=5, scoring="r2")
print("\n5-fold cross-validation R² scores:", scores.round(3))
print(f"Average: {scores.mean():.3f}  (+/- {scores.std():.3f})")
