# Scikit-learn

Train, test and compare machine learning models.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 11_python_libraries/06_scikit_learn
python 01_first_ml_model.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_first_ml_model.py`](01_first_ml_model.py) | Your First Machine Learning Model (Linear Regression) |
| 2 | [`02_classification.py`](02_classification.py) | Classification (predicting a category) |
| 3 | [`03_train_test_and_evaluation.py`](03_train_test_and_evaluation.py) | Train/Test Split and Evaluating Models |

---

### 1. Your First Machine Learning Model (Linear Regression)

1. **What is it?** Scikit-learn (sklearn) is the most popular library for classic ML. Linear regression learns a straight-line relationship to PREDICT a number.
2. **Why do we need it?** It's the "hello world" of machine learning.
3. **How does it work?**
   ```python
   model = LinearRegression()
   model.fit(X, y)
   model.predict(X_new)
   ```
4. **Code example:** run [`01_first_ml_model.py`](01_first_ml_model.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/scikit_learn/`](../../assignments/11_python_libraries/scikit_learn/).
6. **Real-world usage:** Predicting house prices, sales, or delivery times.

---

### 2. Classification (predicting a category)

1. **What is it?** Predicting a LABEL (category) instead of a number. e.g. spam / not spam,  cat / dog,  flower species.
2. **Why do we need it?** Most real-world ML problems are classification problems.
3. **How does it work?**
   ```python
   model = LogisticRegression().fit(X_train, y_train)
   accuracy_score(y_test, model.predict(X_test))
   ```
4. **Code example:** run [`02_classification.py`](02_classification.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/scikit_learn/`](../../assignments/11_python_libraries/scikit_learn/).
6. **Real-world usage:** Fraud detection, sentiment analysis, medical diagnosis.

---

### 3. Train/Test Split and Evaluating Models

1. **What is it?** Checking a model on data it has NEVER seen.
2. **Why do we need it?** A model that only memorises its training data is useless in real life.
3. **How does it work?**
   ```python
   X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
   ```
4. **Code example:** run [`03_train_test_and_evaluation.py`](03_train_test_and_evaluation.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/scikit_learn/`](../../assignments/11_python_libraries/scikit_learn/).
6. **Real-world usage:** Every serious ML project reports test-set metrics and uses cross-validation.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/11_python_libraries/scikit_learn/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../../README.md)
