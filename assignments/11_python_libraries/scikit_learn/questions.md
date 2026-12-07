# Assignments: Scikit-learn & AI Engineering Essentials
Lessons: `11_python_libraries/06_scikit_learn/` and `12_ai_engineering_essentials/`

## 🟢 Easy
1. Load the built-in `load_wine` dataset. Print the number of samples, features and classes.
2. Split it 80/20 with `train_test_split` (`random_state=42`, `stratify=y`). Print the sizes.
3. Train a `DecisionTreeClassifier` and print the test accuracy.

## 🟡 Medium
4. Compare 3 classifiers (Logistic Regression, KNN, Random Forest) on the wine data. Which is best?
5. Wrap KNN in a `Pipeline` with `StandardScaler`. Does scaling improve KNN's accuracy? Why? (Answer in a comment.)
6. Use `cross_val_score` (cv=5) for the best model and print the mean and std.

## 🔴 Challenging
7. **House price model** – Using `datasets/house_prices.csv`, build a full pipeline (impute + scale + one-hot + `RandomForestRegressor`), report test R² and MAE, save it with `joblib`, load it, and predict the price of a new house.
8. **Feature importance** – Print the feature importances of the Random Forest from Q7, from most to least important.

### 🤖 AI connection
Q7 is a complete, deployable ML model. The next step would be putting it behind an API with FastAPI.
