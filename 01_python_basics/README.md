# Python Basics

The building blocks: printing, variables, types, text, numbers and operators.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 01_python_basics
python 01_hello_world.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_hello_world.py`](01_hello_world.py) | Your First Python Program |
| 2 | [`02_variables.py`](02_variables.py) | Variables |
| 3 | [`03_data_types.py`](03_data_types.py) | Data Types |
| 4 | [`04_comments_and_indentation.py`](04_comments_and_indentation.py) | Comments and Indentation |
| 5 | [`05_strings.py`](05_strings.py) | Strings (text) |
| 6 | [`06_string_methods.py`](06_string_methods.py) | String Methods |
| 7 | [`07_numbers.py`](07_numbers.py) | Numbers |
| 8 | [`08_type_conversion.py`](08_type_conversion.py) | Type Conversion (Casting) |
| 9 | [`09_operators.py`](09_operators.py) | Operators and Expressions |
| 10 | [`10_input_output.py`](10_input_output.py) | User Input and Output |

---

### 1. Your First Python Program

1. **What is it?** A program that prints a message on the screen.
2. **Why do we need it?** print() is how you SEE what your code is doing.
3. **How does it work?**
   ```python
   print("Hello, World!")
   ```
4. **Code example:** run [`01_hello_world.py`](01_hello_world.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** Engineers use print() all the time to check values while debugging.

---

### 2. Variables

1. **What is it?** A variable is a NAME that stores a VALUE (like a labelled box).
2. **Why do we need it?** So we can save data and use it again later.
3. **How does it work?**
   ```python
   name = "Asha"
   age = 22
   ```
4. **Code example:** run [`02_variables.py`](02_variables.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** In AI code you store things like  learning_rate = 0.001  or  model_name = "gpt".

---

### 3. Data Types

1. **What is it?** Every value has a TYPE: text, whole number, decimal, True/False ...
2. **Why do we need it?** The type decides what you can do with a value (you can add numbers, but you can't add a number to text without converting it).
3. **How does it work?**
   ```python
   type(3.14)   # <class 'float'>
   ```
4. **Code example:** run [`03_data_types.py`](03_data_types.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** ML data has types too: ages are int, prices are float, labels are str.

---

### 4. Comments and Indentation

1. **What is it?** Comments = notes for humans (Python ignores them). Indentation = spaces at the start of a line that group code into blocks.
2. **Why do we need it?** Comments make code understandable. Indentation is REQUIRED in Python: it is how Python knows which lines belong together.
3. **How does it work?**
   ```python
   if temperature > 30:
       print("Hot!")   # indented = inside the if
   ```
4. **Code example:** run [`04_comments_and_indentation.py`](04_comments_and_indentation.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** Good comments help your team (and future you) understand AI pipelines.

---

### 5. Strings (text)

1. **What is it?** A string is text inside quotes: "hello"
2. **Why do we need it?** Names, messages, file paths, and prompts are all strings.
3. **How does it work?**
   ```python
   name = "Ada"
   print(f"Hello, {name}!")
   print(name[0], name[-1], name[0:2])
   ```
4. **Code example:** run [`05_strings.py`](05_strings.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** LLM prompts are strings! You build them by joining text together.

---

### 6. String Methods

1. **What is it?** Built-in tools attached to every string:  text.upper(), text.split() ...
2. **Why do we need it?** Cleaning and changing text is super common.
3. **How does it work?**
   ```python
   "  Hello AI  ".strip().lower()   # "hello ai"
   "a,b,c".split(",")               # ['a', 'b', 'c']
   ```
4. **Code example:** run [`06_string_methods.py`](06_string_methods.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** Text preprocessing for NLP: lowercase, strip spaces, split into words.

---

### 7. Numbers

1. **What is it?** Python has int (whole numbers) and float (decimal numbers).
2. **Why do we need it?** All of AI is maths: scores, losses, probabilities, weights.
3. **How does it work?**
   ```python
   print(10 / 3, 10 // 3, 10 % 3, 2 ** 3)
   ```
4. **Code example:** run [`07_numbers.py`](07_numbers.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** accuracy = correct / total  -> a float like 0.92

---

### 8. Type Conversion (Casting)

1. **What is it?** Changing a value from one type to another: "5" -> 5
2. **Why do we need it?** input() and files give you TEXT. To do maths you must convert to numbers.
3. **How does it work?**
   ```python
   age = int("25")
   price = float("9.99")
   text = str(100)
   ```
4. **Code example:** run [`08_type_conversion.py`](08_type_conversion.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** Data from CSV files often comes as strings and must be converted.

---

### 9. Operators and Expressions

1. **What is it?** Symbols that do something with values: + - == > and or ...
2. **Why do we need it?** To calculate, compare and make decisions.
3. **How does it work?**
   ```python
   should_save = accuracy > 0.9 and loss < 0.1
   ```
4. **Code example:** run [`09_operators.py`](09_operators.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** if accuracy > 0.9 and loss < 0.1: save the model

---

### 10. User Input and Output

1. **What is it?** input() reads what the user types. print() shows output.
2. **Why do we need it?** To make interactive programs.
3. **How does it work?**
   ```python
   name = input("Your name? ")
   age = int(input("Your age? "))
   ```
4. **Code example:** run [`10_input_output.py`](10_input_output.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/01_basics/`](../assignments/01_basics/).
6. **Real-world usage:** A simple chatbot loop reads user messages with input().

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/01_basics/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
