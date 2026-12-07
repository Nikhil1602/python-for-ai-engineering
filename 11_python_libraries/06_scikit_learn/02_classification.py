"""
Topic: Classification (predicting a category)
---------------------------------------------
What is it?   Predicting a LABEL (category) instead of a number.
              e.g. spam / not spam,  cat / dog,  flower species.
Why need it?  Most real-world ML problems are classification problems.
Real world:   Fraud detection, sentiment analysis, medical diagnosis.

Run me:  python 02_classification.py
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1) Load a built-in dataset: 150 iris flowers, 4 measurements each, 3 species
iris = load_iris()
X, y = iris.data, iris.target
print("Features:", iris.feature_names)
print("Classes:", list(iris.target_names))
print("Data shape:", X.shape)

# 2) Split into TRAINING data (to learn) and TEST data (to check on unseen data)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"Train size: {len(X_train)}, Test size: {len(X_test)}")

# 3) Try several models - they all use the same fit/predict methods!
models = {
    "Logistic Regression": LogisticRegression(max_iter=200),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "K-Nearest Neighbors": KNeighborsClassifier(n_neighbors=5),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"{name:20s} accuracy: {accuracy_score(y_test, predictions):.2%}")

# 4) Look deeper at one model
best = models["Logistic Regression"]
predictions = best.predict(X_test)
print("\nConfusion matrix (rows = true, columns = predicted):")
print(confusion_matrix(y_test, predictions))
print("\nClassification report:")
print(classification_report(y_test, predictions, target_names=iris.target_names))

# 5) Predict a brand-new flower
new_flower = [[5.1, 3.5, 1.4, 0.2]]
predicted_class = best.predict(new_flower)[0]
probabilities = best.predict_proba(new_flower)[0]
print("New flower is predicted as:", iris.target_names[predicted_class])
print("Probabilities:", dict(zip(iris.target_names, probabilities.round(3))))
