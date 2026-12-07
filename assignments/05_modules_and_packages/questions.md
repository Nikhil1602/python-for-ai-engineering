# Assignments: Modules, Packages & Virtual Environments
Lessons: `05_modules_and_packages/`

## 🟢 Easy
1. **math module** – Use the `math` module to print: √144, 5! (`math.factorial`), and the area of a circle with radius 7.
2. **random module** – Simulate rolling a dice 10 times with `random.randint`. Use `random.seed(1)` so the result is the same every run.
3. **datetime** – Print today's date as `DD-MM-YYYY` and the date 100 days from today.

## 🟡 Medium
4. **Your own module** – Create a file `string_utils.py` with two functions: `reverse(text)` and `count_vowels(text)`. Import and use them from another file `use_string_utils.py`.
5. **Counter** – Use `collections.Counter` to find the 3 most common letters in `"mississippi"`.

## 🔴 Challenging
6. **Your own package** – Create a package folder `ml_helpers/` with `__init__.py`, `metrics.py` (a function `accuracy(y_true, y_pred)`) and `data.py` (a function `train_test_split(data, test_ratio)` that shuffles and splits a list). Use both from a script.
7. **Virtual environment** – In a new folder: create a venv, activate it, install `requests`, save a `requirements.txt`, then deactivate. Write the commands you used in a file `venv_steps.txt`.

### 🤖 AI connection
Real AI projects are packages exactly like Q6: `data.py`, `model.py`, `metrics.py`, `train.py`.
