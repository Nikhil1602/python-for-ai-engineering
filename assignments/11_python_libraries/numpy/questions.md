# Assignments: NumPy
Lessons: `11_python_libraries/01_numpy/`

## 🟢 Easy
1. Create an array of numbers 1–20. Print its shape, sum, mean and the numbers greater than 10.
2. Create a 3×3 array of zeros and set the middle element to 5.
3. Multiply `[1, 2, 3]` by `[4, 5, 6]` element-wise and compute their dot product.

## 🟡 Medium
4. Create a 4×5 array of random integers 0–100 (use `default_rng(seed=0)`). Print the mean of each row and the max of each column.
5. Reshape `np.arange(24)` into shape `(2, 3, 4)`, then into `(6, -1)`.
6. Normalise `[10, 20, 30, 40, 50]` to the range 0–1 (min-max) and also to mean 0 / std 1 (z-score).

## 🔴 Challenging
7. **Softmax** – Write `softmax(x)` that turns scores into probabilities that sum to 1: `exp(x) / sum(exp(x))`. Test with `[2.0, 1.0, 0.1]`.
8. **Linear layer** – Given `X` (shape 4×3), weights `W` (3×2) and bias `b` (2,), compute `X @ W + b`, then apply ReLU (`np.maximum(0, ...)`).
9. **Accuracy without loops** – Given `y_true` and `y_pred` arrays, compute accuracy in one line.

### 🤖 AI connection
Q7 and Q8 are exactly what happens inside a neural network layer!
