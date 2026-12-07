"""
Topic: Your First Machine Learning Model (Linear Regression)
------------------------------------------------------------
What is it?   Scikit-learn (sklearn) is the most popular library for classic ML.
              Linear regression learns a straight-line relationship to PREDICT a number.
Why need it?  It's the "hello world" of machine learning.
Real world:   Predicting house prices, sales, or delivery times.

The 4 steps you'll use with EVERY sklearn model:
    1. model = SomeModel()      -> create
    2. model.fit(X, y)          -> train (learn from examples)
    3. model.predict(X_new)     -> predict
    4. evaluate                 -> how good is it?

Install: pip install scikit-learn
Run me:  python 01_first_ml_model.py
"""

import numpy as np
from sklearn.linear_model import LinearRegression

# Tiny dataset: house size (sq ft) -> price (in lakhs)
# X must be 2D: rows = examples, columns = features
X = np.array([[500], [750], [1000], [1250], [1500], [2000]])
y = np.array([25, 36, 50, 61, 74, 99])

# 1) Create the model
model = LinearRegression()

# 2) Train it
model.fit(X, y)

# What did it learn?  price = slope * size + intercept
print(f"Learned slope (price per sq ft): {model.coef_[0]:.4f}")
print(f"Learned intercept: {model.intercept_:.2f}")

# 3) Predict for new houses
new_houses = np.array([[800], [1800]])
predictions = model.predict(new_houses)
for size, price in zip(new_houses.ravel(), predictions):
    print(f"A {size} sq ft house -> predicted price: {price:.1f} lakhs")

# 4) Evaluate: R² score (1.0 = perfect, 0 = useless)
print(f"R² score on training data: {model.score(X, y):.3f}")
