# File Handling

Read and write text, CSV and JSON files.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 06_file_handling
python 01_read_write_text_files.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_read_write_text_files.py`](01_read_write_text_files.py) | Reading and Writing Text Files |
| 2 | [`02_working_with_paths.py`](02_working_with_paths.py) | Working with Paths and Folders (pathlib) |
| 3 | [`03_csv_files.py`](03_csv_files.py) | CSV Files |
| 4 | [`04_json_files.py`](04_json_files.py) | JSON Files |

---

### 1. Reading and Writing Text Files

1. **What is it?** Saving data to a file and loading it back.
2. **Why do we need it?** Data in variables disappears when the program ends. Files keep it.
3. **How does it work?**
   ```python
   with open("notes.txt", "w") as f:
       f.write("Hello\n")
   ```
4. **Code example:** run [`01_read_write_text_files.py`](01_read_write_text_files.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/06_file_handling/`](../assignments/06_file_handling/).
6. **Real-world usage:** Saving training logs, reading text datasets, writing results.

---

### 2. Working with Paths and Folders (pathlib)

1. **What is it?** pathlib.Path is the modern way to handle file and folder paths.
2. **Why do we need it?** Windows paths use backslashes, Mac/Linux paths use forward slashes. pathlib handles that for you.
3. **How does it work?**
   ```python
   from pathlib import Path
   for p in Path("data").glob("*.csv"): ...
   ```
4. **Code example:** run [`02_working_with_paths.py`](02_working_with_paths.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/06_file_handling/`](../assignments/06_file_handling/).
6. **Real-world usage:** Looping through a folder of images or CSV files to build a dataset.

---

### 3. CSV Files

1. **What is it?** CSV = Comma-Separated Values. A simple table stored as text: name,age,city Asha,22,Pune
2. **Why do we need it?** The most common format for datasets.
3. **How does it work?**
   ```python
   with open("data.csv") as f:
       rows = list(csv.DictReader(f))
   ```
4. **Code example:** run [`03_csv_files.py`](03_csv_files.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/06_file_handling/`](../assignments/06_file_handling/).
6. **Real-world usage:** Most beginner ML datasets (Kaggle etc.) are CSV files. Later you'll use pandas for this, but it's good to know the basics.

---

### 4. JSON Files

1. **What is it?** JSON = JavaScript Object Notation. Text that looks like Python dicts/lists.
2. **Why do we need it?** The standard format for APIs, configs and saving structured data.
3. **How does it work?**
   ```python
   json.dump(config, f, indent=4)
   config = json.load(f)
   ```
4. **Code example:** run [`04_json_files.py`](04_json_files.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/06_file_handling/`](../assignments/06_file_handling/).
6. **Real-world usage:** Model configs, API responses from OpenAI/Hugging Face, saved results.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/06_file_handling/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
