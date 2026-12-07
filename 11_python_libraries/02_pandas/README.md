# Pandas

Load, explore, clean and summarise tables of data.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 11_python_libraries/02_pandas
python 01_series_and_dataframes.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_series_and_dataframes.py`](01_series_and_dataframes.py) | Pandas Series and DataFrames |
| 2 | [`02_reading_and_exploring_data.py`](02_reading_and_exploring_data.py) | Reading and Exploring a Dataset |
| 3 | [`03_filtering_and_sorting.py`](03_filtering_and_sorting.py) | Filtering, Sorting and Selecting with Pandas |
| 4 | [`04_cleaning_data.py`](04_cleaning_data.py) | Cleaning Data with Pandas |
| 5 | [`05_grouping_and_aggregation.py`](05_grouping_and_aggregation.py) | Grouping and Aggregation |

---

### 1. Pandas Series and DataFrames

1. **What is it?** Pandas = Excel inside Python. Series    -> one column of data DataFrame -> a whole table (rows and columns)
2. **Why do we need it?** Almost every ML project starts by loading and exploring data with pandas.
3. **How does it work?**
   ```python
   df = pd.DataFrame({"name": ["Asha"], "age": [22]})
   df["age"].mean()
   ```
4. **Code example:** run [`01_series_and_dataframes.py`](01_series_and_dataframes.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/pandas/`](../../assignments/11_python_libraries/pandas/).
6. **Real-world usage:** df = pd.read_csv("data.csv")  -> clean -> train a model.

---

### 2. Reading and Exploring a Dataset

1. **What is it?** Loading a CSV file and getting to know the data.
2. **Why do we need it?** You must UNDERSTAND your data before training any model. This step is called EDA (Exploratory Data Analysis).
3. **How does it work?**
   ```python
   df = pd.read_csv("data.csv")
   df.info(); df.describe(); df.isnull().sum()
   ```
4. **Code example:** run [`02_reading_and_exploring_data.py`](02_reading_and_exploring_data.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/pandas/`](../../assignments/11_python_libraries/pandas/).
6. **Real-world usage:** The first 30 minutes of every ML project look like this file.

---

### 3. Filtering, Sorting and Selecting with Pandas

1. **What is it?** Getting only the rows you want, in the order you want.
2. **Why do we need it?** To answer questions about your data and to prepare subsets.
3. **How does it work?**
   ```python
   df[(df["city"] == "Pune") & (df["score"] > 60)]
   df.sort_values("score", ascending=False)
   ```
4. **Code example:** run [`03_filtering_and_sorting.py`](03_filtering_and_sorting.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/pandas/`](../../assignments/11_python_libraries/pandas/).
6. **Real-world usage:** "Show me all customers from Pune who spent more than 10,000."

---

### 4. Cleaning Data with Pandas

1. **What is it?** Fixing missing values, duplicates and wrong types.
2. **Why do we need it?** "Garbage in, garbage out" - models trained on messy data give bad results.
3. **How does it work?**
   ```python
   df = df.drop_duplicates()
   df["age"] = df["age"].fillna(df["age"].median())
   ```
4. **Code example:** run [`04_cleaning_data.py`](04_cleaning_data.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/pandas/`](../../assignments/11_python_libraries/pandas/).
6. **Real-world usage:** Data cleaning is often 60-80% of a data/ML engineer's time!

---

### 5. Grouping and Aggregation

1. **What is it?** Split data into groups and calculate a summary for each group.
2. **Why do we need it?** To compare categories: "average score per city", "sales per month".
3. **How does it work?**
   ```python
   df.groupby("city")["score"].mean()
   ```
4. **Code example:** run [`05_grouping_and_aggregation.py`](05_grouping_and_aggregation.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/pandas/`](../../assignments/11_python_libraries/pandas/).
6. **Real-world usage:** Business dashboards, feature engineering, checking class balance.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/11_python_libraries/pandas/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../../README.md)
