"""Solutions: NumPy (Q1-Q9)"""

import numpy as np

# Q1
arr = np.arange(1, 21)
print(arr.shape, arr.sum(), arr.mean(), arr[arr > 10])

# Q2
grid = np.zeros((3, 3))
grid[1, 1] = 5
print(grid)

# Q3
a, b = np.array([1, 2, 3]), np.array([4, 5, 6])
print("Element-wise:", a * b, "| Dot:", a @ b)

# Q4
rng = np.random.default_rng(seed=0)
data = rng.integers(0, 101, size=(4, 5))
print(data)
print("Row means:", data.mean(axis=1))
print("Column max:", data.max(axis=0))

# Q5
x = np.arange(24)
print(x.reshape(2, 3, 4).shape, x.reshape(6, -1).shape)

# Q6
values = np.array([10, 20, 30, 40, 50])
print("Min-max:", (values - values.min()) / (values.max() - values.min()))
print("Z-score:", ((values - values.mean()) / values.std()).round(3))

# Q7
def softmax(x):
    x = np.asarray(x, dtype=float)
    exps = np.exp(x - x.max())       # subtracting the max avoids overflow
    return exps / exps.sum()

probs = softmax([2.0, 1.0, 0.1])
print("Softmax:", probs.round(3), "sum =", probs.sum())

# Q8
X = rng.normal(size=(4, 3))
W = rng.normal(size=(3, 2))
b = np.array([0.1, -0.2])
output = np.maximum(0, X @ W + b)
print("Layer output shape:", output.shape)
print(output.round(3))

# Q9
y_true = np.array([1, 0, 1, 1, 0])
y_pred = np.array([1, 0, 0, 1, 0])
print("Accuracy:", (y_true == y_pred).mean())
