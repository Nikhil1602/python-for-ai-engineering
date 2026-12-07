# Data Structures

Store many values: lists, tuples, sets, dictionaries and comprehensions.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 03_data_structures
python 01_lists.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_lists.py`](01_lists.py) | Lists |
| 2 | [`02_tuples.py`](02_tuples.py) | Tuples |
| 3 | [`03_sets.py`](03_sets.py) | Sets |
| 4 | [`04_dictionaries.py`](04_dictionaries.py) | Dictionaries |
| 5 | [`05_nested_structures.py`](05_nested_structures.py) | Nested Data Structures |
| 6 | [`06_list_comprehensions.py`](06_list_comprehensions.py) | List (and Dict/Set) Comprehensions |

---

### 1. Lists

1. **What is it?** An ORDERED, CHANGEABLE collection of items:  [1, 2, 3]
2. **Why do we need it?** To store many values in one variable.
3. **How does it work?**
   ```python
   colors = ["red", "green"]
   colors.append("blue")
   print(colors[0], len(colors))
   ```
4. **Code example:** run [`01_lists.py`](01_lists.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/03_data_structures/`](../assignments/03_data_structures/).
6. **Real-world usage:** A list of training losses, a list of file names, a batch of predictions.

---

### 2. Tuples

1. **What is it?** An ORDERED collection that CANNOT be changed:  (1, 2, 3)
2. **Why do we need it?** For data that should stay fixed, like coordinates or settings.
3. **How does it work?**
   ```python
   shape = (224, 224, 3)
   height, width, channels = shape
   ```
4. **Code example:** run [`02_tuples.py`](02_tuples.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/03_data_structures/`](../assignments/03_data_structures/).
6. **Real-world usage:** Image shapes are tuples:  (height, width, channels) = (224, 224, 3)

---

### 3. Sets

1. **What is it?** An UNORDERED collection with NO DUPLICATES:  {1, 2, 3}
2. **Why do we need it?** Remove duplicates fast and compare groups.
3. **How does it work?**
   ```python
   unique = set([1, 1, 2, 3])   # {1, 2, 3}
   a & b   # common items
   ```
4. **Code example:** run [`03_sets.py`](03_sets.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/03_data_structures/`](../assignments/03_data_structures/).
6. **Real-world usage:** Find the unique words in a text (the "vocabulary" in NLP).

---

### 4. Dictionaries

1. **What is it?** A collection of KEY: VALUE pairs:  {"name": "Asha", "age": 22}
2. **Why do we need it?** To look up values by a meaningful name instead of a number position.
3. **How does it work?**
   ```python
   config = {"epochs": 10, "lr": 0.001}
   config["epochs"] = 20
   config.get("batch", 32)
   ```
4. **Code example:** run [`04_dictionaries.py`](04_dictionaries.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/03_data_structures/`](../assignments/03_data_structures/).
6. **Real-world usage:** JSON from APIs, model settings (config), word counts.

---

### 5. Nested Data Structures

1. **What is it?** Lists and dictionaries inside each other.
2. **Why do we need it?** Real data is rarely flat.
3. **How does it work?**
   ```python
   response["data"]["predictions"][0]["label"]
   ```
4. **Code example:** run [`05_nested_structures.py`](05_nested_structures.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/03_data_structures/`](../assignments/03_data_structures/).
6. **Real-world usage:** API responses (JSON) are almost always nested dictionaries and lists.

---

### 6. List (and Dict/Set) Comprehensions

1. **What is it?** A short, one-line way to build a new list from another list.
2. **Why do we need it?** Less code, easy to read once you know the pattern.
3. **How does it work?**
   ```python
   squares = [n * n for n in numbers if n > 0]
   ```
4. **Code example:** run [`06_list_comprehensions.py`](06_list_comprehensions.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/03_data_structures/`](../assignments/03_data_structures/).
6. **Real-world usage:** Cleaning a list of texts, or normalising a list of numbers.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/03_data_structures/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
