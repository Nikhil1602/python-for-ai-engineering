"""
Topic: NumPy Indexing, Filtering and Reshaping
----------------------------------------------
What is it?   Picking parts of an array, and changing its shape.
Why need it?  To select rows/columns of data and get shapes that models expect.
Real world:   X = data[:, :-1] (all features), y = data[:, -1] (labels)
              image.reshape(1, 28, 28) before giving it to a model.

Run me:  python 03_indexing_and_reshaping.py
"""

import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print("First:", arr[0], "| Last:", arr[-1])
print("Slice [1:4]:", arr[1:4])

# 2D indexing:  array[row, column]
data = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])
print("Row 0:", data[0])
print("Element row 1, col 2:", data[1, 2])
print("Column 1:", data[:, 1])           # ":" means "all rows"
print("Top-left 2x2:\n", data[:2, :2])

# Boolean filtering (super useful!)
scores = np.array([45, 82, 67, 91, 38])
passed = scores >= 50
print("Passed mask:", passed)
print("Passing scores:", scores[passed])
print("Scores above 80:", scores[scores > 80])
print("Replace fails with 0:", np.where(scores >= 50, scores, 0))

# Reshaping (total size must stay the same)
numbers = np.arange(12)
print("Original:", numbers)
print("Reshape to 3x4:\n", numbers.reshape(3, 4))
print("Reshape to 2x?:\n", numbers.reshape(2, -1))   # -1 = "work it out for me"
print("Flatten back:", numbers.reshape(3, 4).flatten())

# Transpose: swap rows and columns
print("Transpose:\n", data.T)

# Join arrays
a = np.array([1, 2])
b = np.array([3, 4])
print("Stack as rows:\n", np.vstack([a, b]))
print("Join end-to-end:", np.concatenate([a, b]))

# Real-world example: split features (X) and labels (y)
dataset = np.array([[5.1, 3.5, 0],
                    [6.2, 2.9, 1],
                    [5.9, 3.0, 1]])
X = dataset[:, :-1]     # every column except the last
y = dataset[:, -1]      # only the last column
print("Features X:\n", X)
print("Labels y:", y)
