"""
Topic: NumPy Arrays
-------------------
What is it?   NumPy gives you the "array": a fast grid of numbers.
Why need it?  Python lists are slow for maths on millions of numbers.
              NumPy is fast and is the foundation of pandas, scikit-learn, PyTorch...
Real world:   Images, audio, embeddings and model weights are all arrays of numbers.

Install: pip install numpy
Run me:  python 01_numpy_arrays.py
"""

import numpy as np      # "np" is the standard nickname

# 1) Create arrays from lists
a = np.array([1, 2, 3, 4])
matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])
print("1D array:", a)
print("2D array:\n", matrix)

# 2) Important properties
print("Shape:", matrix.shape)      # (rows, columns) -> (2, 3)
print("Dimensions:", matrix.ndim)  # 2
print("Size:", matrix.size)        # total items -> 6
print("Data type:", matrix.dtype)  # int64

# 3) Ready-made arrays
print("Zeros:\n", np.zeros((2, 3)))
print("Ones:", np.ones(4))
print("Range:", np.arange(0, 10, 2))          # like range()
print("Evenly spaced:", np.linspace(0, 1, 5))  # 5 numbers from 0 to 1
print("Identity matrix:\n", np.eye(3))

# 4) Random numbers (very common in ML)
rng = np.random.default_rng(seed=42)          # seed -> same results every run
print("Random 0..1:", rng.random(3))
print("Random ints:", rng.integers(1, 100, size=5))
print("Normal distribution:", rng.normal(loc=0, scale=1, size=3).round(2))

# 5) Lists vs arrays
python_list = [1, 2, 3]
print("List * 2: ", python_list * 2)          # repeats the list!
print("Array * 2:", np.array(python_list) * 2)  # multiplies every number

# Real-world example: a tiny grayscale "image" (3x3 pixels, 0=black, 255=white)
image = np.array([[0, 128, 255],
                  [64, 192, 32],
                  [255, 0, 128]])
print("Image shape:", image.shape)
print("Normalised to 0..1:\n", (image / 255).round(2))
