# Functions

Write reusable blocks of code - the heart of clean programs.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 04_functions
python 01_functions_basics.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_functions_basics.py`](01_functions_basics.py) | Functions |
| 2 | [`02_parameters_and_arguments.py`](02_parameters_and_arguments.py) | Parameters and Arguments |
| 3 | [`03_return_values.py`](03_return_values.py) | Return Values |
| 4 | [`04_scope.py`](04_scope.py) | Variable Scope |
| 5 | [`05_lambda_functions.py`](05_lambda_functions.py) | Lambda Functions |
| 6 | [`06_map_filter_zip.py`](06_map_filter_zip.py) | map(), filter(), zip() and enumerate() |
| 7 | [`07_recursion.py`](07_recursion.py) | Recursion |
| 8 | [`08_type_hints.py`](08_type_hints.py) | Type Hints |

---

### 1. Functions

1. **What is it?** A named block of reusable code. You DEFINE it once and CALL it many times.
2. **Why do we need it?** Avoid repeating code, and split big problems into small pieces.
3. **How does it work?**
   ```python
   def add(a, b):
       return a + b
   
   add(2, 3)   # 5
   ```
4. **Code example:** run [`01_functions_basics.py`](01_functions_basics.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** def preprocess(text): ...   def train_model(data): ...

---

### 2. Parameters and Arguments

1. **What is it?** Parameters = names in the function definition. Arguments  = actual values you pass when calling.
2. **Why do we need it?** To make one function work with many different inputs.
3. **How does it work?**
   ```python
   def train(epochs=5, lr=0.01): ...
   train(epochs=20)
   ```
4. **Code example:** run [`02_parameters_and_arguments.py`](02_parameters_and_arguments.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** train(model, epochs=10, learning_rate=0.001)

---

### 3. Return Values

1. **What is it?** return sends a result back from a function and ends the function.
2. **Why do we need it?** So other parts of the program can use the result.
3. **How does it work?**
   ```python
   def min_max(nums):
       return min(nums), max(nums)
   low, high = min_max([3, 9, 1])
   ```
4. **Code example:** run [`03_return_values.py`](03_return_values.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** predictions = model_predict(data)

---

### 4. Variable Scope

1. **What is it?** WHERE a variable can be used. Local  -> created inside a function, only lives there. Global -> created outside functions, visible everywhere.
2. **Why do we need it?** To avoid confusing bugs when names clash.
3. **How does it work?**
   ```python
   MODEL = "x"        # global
   def f():
       result = 1     # local - only exists inside f()
   ```
4. **Code example:** run [`04_scope.py`](04_scope.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** Keep settings as global CONSTANTS, keep working values local.

---

### 5. Lambda Functions

1. **What is it?** A tiny, one-line, nameless function:  lambda x: x * 2
2. **Why do we need it?** Handy for short operations, especially as an argument to sorted(), map(), filter() or pandas .apply().
3. **How does it work?**
   ```python
   sorted(students, key=lambda s: s[1])
   ```
4. **Code example:** run [`05_lambda_functions.py`](05_lambda_functions.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** df["price"].apply(lambda p: p * 1.18)   # add tax in pandas

---

### 6. map(), filter(), zip() and enumerate()

1. **What is it?** Built-in helpers for working with sequences. map    -> apply a function to every item filter -> keep only items that pass a test zip    -> pair items from two (or more) lists
2. **Why do we need it?** Common data-processing patterns in a few words.
3. **How does it work?**
   ```python
   list(map(str, [1, 2]))
   for x, y in zip(features, labels): ...
   ```
4. **Code example:** run [`06_map_filter_zip.py`](06_map_filter_zip.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** zip(features, labels) pairs inputs with their correct answers.

---

### 7. Recursion

1. **What is it?** A function that calls ITSELF to solve a smaller version of the problem.
2. **Why do we need it?** Some problems (trees, folders, nested data) are naturally recursive.
3. **How does it work?**
   ```python
   def factorial(n):
       if n <= 1:
           return 1           # base case
       return n * factorial(n - 1)
   ```
4. **Code example:** run [`07_recursion.py`](07_recursion.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** Walking through nested JSON or folder structures; decision trees.

---

### 8. Type Hints

1. **What is it?** Optional labels that say what TYPE a variable or function expects.
2. **Why do we need it?** Makes code easier to read and helps editors catch mistakes. Python does NOT enforce them at runtime - they are hints.
3. **How does it work?**
   ```python
   def greet(name: str) -> str:
       return f"Hi {name}"
   ```
4. **Code example:** run [`08_type_hints.py`](08_type_hints.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/04_functions/`](../assignments/04_functions/).
6. **Real-world usage:** Modern AI libraries (FastAPI, Pydantic, LangChain) use type hints everywhere.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/04_functions/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
