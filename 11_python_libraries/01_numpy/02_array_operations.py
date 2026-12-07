"""
Topic: NumPy Operations and Maths
---------------------------------
What is it?   Doing maths on whole arrays at once ("vectorisation").
Why need it?  No slow for-loops needed - one line works on every number.
Real world:   Computing predictions, errors, averages and normalising features.

Run me:  python 02_array_operations.py
"""

import numpy as np

prices = np.array([100, 200, 300, 400])

# Element-wise maths: applies to EVERY item
print("Prices + 10:", prices + 10)
print("Prices * 1.18 (add tax):", prices * 1.18)
print("Square root:", np.sqrt(prices).round(2))

# Two arrays of the same shape
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
print("a + b:", a + b)
print("a * b:", a * b)

# Statistics
scores = np.array([72, 85, 90, 66, 95, 88])
print("Mean:", scores.mean())
print("Median:", np.median(scores))
print("Std deviation:", scores.std().round(2))
print("Min/Max:", scores.min(), scores.max())
print("Index of max:", scores.argmax())

# Statistics along rows/columns of a 2D array
marks = np.array([[80, 90, 70],    # student 1
                  [60, 75, 85]])   # student 2
print("Average per student (axis=1):", marks.mean(axis=1))
print("Average per subject (axis=0):", marks.mean(axis=0))

# Dot product and matrix multiplication (the core maths of neural networks)
weights = np.array([0.5, 0.3, 0.2])
features = np.array([10, 20, 30])
print("Dot product:", np.dot(features, weights))    # 10*0.5 + 20*0.3 + 30*0.2

X = np.array([[1, 2], [3, 4]])
W = np.array([[1, 0], [0, 1]])
print("Matrix multiply X @ W:\n", X @ W)

# Broadcasting: NumPy "stretches" smaller arrays to match
data = np.array([[1, 2, 3],
                 [4, 5, 6]])
column_means = data.mean(axis=0)
print("Centered data (data - column mean):\n", data - column_means)

# Real-world example: Mean Squared Error between predictions and true values
y_true = np.array([3.0, 5.0, 2.5])
y_pred = np.array([2.5, 5.0, 3.0])
mse = np.mean((y_true - y_pred) ** 2)
print("Mean Squared Error:", mse)

# Real-world example: the sigmoid activation function
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

print("Sigmoid:", sigmoid(np.array([-2, 0, 2])).round(3))
