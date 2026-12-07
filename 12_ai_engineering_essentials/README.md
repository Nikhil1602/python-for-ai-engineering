# AI Engineering Essentials

Datasets, preprocessing, pipelines and a complete end-to-end ML project.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 12_ai_engineering_essentials
python 01_working_with_datasets.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_working_with_datasets.py`](01_working_with_datasets.py) | Working with Datasets |
| 2 | [`02_data_preprocessing.py`](02_data_preprocessing.py) | Data Preprocessing for Machine Learning |
| 3 | [`03_ml_pipeline.py`](03_ml_pipeline.py) | Scikit-learn Pipelines |
| 4 | [`04_end_to_end_project.py`](04_end_to_end_project.py) | End-to-End Mini ML Project |
| 📖 | [`05_next_steps_for_ai_engineers.md`](05_next_steps_for_ai_engineers.md) | Next Steps For Ai Engineers (reading) |

---

### 1. Working with Datasets

1. **What is it?** Where datasets come from and how to get them into Python.
2. **Why do we need it?** No data = no AI. Knowing your data sources saves hours.
3. **How does it work?**
   ```python
   X = df.drop(columns=["price"]); y = df["price"]
   ```
4. **Code example:** run [`01_working_with_datasets.py`](01_working_with_datasets.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/scikit_learn/`](../assignments/11_python_libraries/scikit_learn/).
6. **Real-world usage:** Kaggle CSVs, scikit-learn's toy datasets, Hugging Face datasets, APIs, databases.

---

### 2. Data Preprocessing for Machine Learning

1. **What is it?** Turning raw data into clean NUMBERS that a model can learn from.
2. **Why do we need it?** Models can't read text, can't handle missing values, and get confused when one feature is 1000x bigger than another.
3. **How does it work?**
   ```python
   scaler = StandardScaler()
   X_train = scaler.fit_transform(X_train)
   X_test = scaler.transform(X_test)
   ```
4. **Code example:** run [`02_data_preprocessing.py`](02_data_preprocessing.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/scikit_learn/`](../assignments/11_python_libraries/scikit_learn/).
6. **Real-world usage:** Every ML pipeline has these steps before training.

---

### 3. Scikit-learn Pipelines

1. **What is it?** A Pipeline chains preprocessing + model into ONE object.
2. **Why do we need it?** - No forgetting steps on new data - No "data leakage" (test data sneaking into training) - Easy to save and reuse
3. **How does it work?**
   ```python
   pipe = Pipeline([("prep", preprocessor), ("model", LinearRegression())])
   pipe.fit(X_train, y_train)
   ```
4. **Code example:** run [`03_ml_pipeline.py`](03_ml_pipeline.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/scikit_learn/`](../assignments/11_python_libraries/scikit_learn/).
6. **Real-world usage:** This is how real ML models are packaged before deployment.

---

### 4. End-to-End Mini ML Project

1. **What is it?** The full journey: data -> clean -> train -> evaluate -> save -> load -> predict.
2. **Why do we need it?** This is the shape of almost every ML project you'll ever build.
3. **How does it work?**
   ```python
   joblib.dump(model, "model.joblib")
   model = joblib.load("model.joblib")
   ```
4. **Code example:** run [`04_end_to_end_project.py`](04_end_to_end_project.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/scikit_learn/`](../assignments/11_python_libraries/scikit_learn/).
6. **Real-world usage:** Exactly what happens before a model is put behind an API.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/11_python_libraries/scikit_learn/ + assignments/mini_projects/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
