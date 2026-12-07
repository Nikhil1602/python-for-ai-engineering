# NumPy

Fast maths on arrays - the foundation of all AI libraries.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 11_python_libraries/01_numpy
python 01_numpy_arrays.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_numpy_arrays.py`](01_numpy_arrays.py) | NumPy Arrays |
| 2 | [`02_array_operations.py`](02_array_operations.py) | NumPy Operations and Maths |
| 3 | [`03_indexing_and_reshaping.py`](03_indexing_and_reshaping.py) | NumPy Indexing, Filtering and Reshaping |

---

### 1. NumPy Arrays

1. **What is it?** NumPy gives you the "array": a fast grid of numbers.
2. **Why do we need it?** Python lists are slow for maths on millions of numbers. NumPy is fast and is the foundation of pandas, scikit-learn, PyTorch...
3. **How does it work?**
   ```python
   a = np.array([[1, 2], [3, 4]])
   a.shape   # (2, 2)
   ```
4. **Code example:** run [`01_numpy_arrays.py`](01_numpy_arrays.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/numpy/`](../../assignments/11_python_libraries/numpy/).
6. **Real-world usage:** Images, audio, embeddings and model weights are all arrays of numbers.

---

### 2. NumPy Operations and Maths

1. **What is it?** Doing maths on whole arrays at once ("vectorisation").
2. **Why do we need it?** No slow for-loops needed - one line works on every number.
3. **How does it work?**
   ```python
   prices * 1.18          # every element
   X @ W                  # matrix multiply
   scores.mean(axis=0)
   ```
4. **Code example:** run [`02_array_operations.py`](02_array_operations.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/numpy/`](../../assignments/11_python_libraries/numpy/).
6. **Real-world usage:** Computing predictions, errors, averages and normalising features.

---

### 3. NumPy Indexing, Filtering and Reshaping

1. **What is it?** Picking parts of an array, and changing its shape.
2. **Why do we need it?** To select rows/columns of data and get shapes that models expect.
3. **How does it work?**
   ```python
   X = data[:, :-1]; y = data[:, -1]
   scores[scores > 50]
   arr.reshape(3, 4)
   ```
4. **Code example:** run [`03_indexing_and_reshaping.py`](03_indexing_and_reshaping.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/numpy/`](../../assignments/11_python_libraries/numpy/).
6. **Real-world usage:** X = data[:, :-1] (all features), y = data[:, -1] (labels) image.reshape(1, 28, 28) before giving it to a model.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/11_python_libraries/numpy/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../../README.md)
