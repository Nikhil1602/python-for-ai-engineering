# Modules, Packages & Virtual Environments

Organise code into files and folders, and install libraries safely.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 05_modules_and_packages
python 01_importing_modules.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_importing_modules.py`](01_importing_modules.py) | Modules and Importing |
| 2 | [`02_using_my_module.py`](02_using_my_module.py) | Creating and Using Your Own Module |
| 3 | [`03_using_my_package.py`](03_using_my_package.py) | Packages |
| 4 | [`04_useful_builtin_modules.py`](04_useful_builtin_modules.py) | Useful Built-in Modules (the "standard library") |
| 📖 | [`05_virtual_env_and_pip.md`](05_virtual_env_and_pip.md) | Virtual Env And Pip (reading) |

---

### 1. Modules and Importing

1. **What is it?** A module is just a .py file with code you can reuse. import lets you use code from another module.
2. **Why do we need it?** Don't reinvent the wheel - Python comes with many ready-made modules, and libraries like numpy and pandas are modules too.
3. **How does it work?**
   ```python
   import math
   from datetime import date
   import numpy as np
   ```
4. **Code example:** run [`01_importing_modules.py`](01_importing_modules.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/05_modules_and_packages/`](../assignments/05_modules_and_packages/).
6. **Real-world usage:** import numpy as np   /   from sklearn.linear_model import LinearRegression

---

### 2. Creating and Using Your Own Module

1. **What is it?** Put functions in a .py file (my_math_utils.py) and import them elsewhere.
2. **Why do we need it?** Keeps big projects organised: one file for data loading, one for training, one for utilities...
3. **How does it work?**
   ```python
   import my_math_utils
   my_math_utils.add(2, 3)
   ```
4. **Code example:** run [`02_using_my_module.py`](02_using_my_module.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/05_modules_and_packages/`](../assignments/05_modules_and_packages/).
6. **Real-world usage:** Every AI project has files like utils.py, data.py, model.py.

---

### 3. Packages

1. **What is it?** A package is a FOLDER containing modules plus an __init__.py file.
2. **Why do we need it?** To group related modules together.
3. **How does it work?**
   ```python
   from my_package.text_tools import count_words
   ```
4. **Code example:** run [`03_using_my_package.py`](03_using_my_package.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/05_modules_and_packages/`](../assignments/05_modules_and_packages/).
6. **Real-world usage:** sklearn is a package: sklearn.model_selection, sklearn.metrics, ...

---

### 4. Useful Built-in Modules (the "standard library")

1. **What is it?** Modules that come with Python - no installation needed.
2. **Why do we need it?** They solve everyday problems: dates, randomness, files, counting.
3. **How does it work?**
   ```python
   from collections import Counter
   Counter("ai ml ai".split())
   ```
4. **Code example:** run [`04_useful_builtin_modules.py`](04_useful_builtin_modules.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/05_modules_and_packages/`](../assignments/05_modules_and_packages/).
6. **Real-world usage:** random.seed() for reproducible ML experiments, pathlib for dataset paths, collections.Counter for word counts.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/05_modules_and_packages/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
