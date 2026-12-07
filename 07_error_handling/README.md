# Error Handling

Stop your programs from crashing, and log what happens.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 07_error_handling
python 01_try_except.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_try_except.py`](01_try_except.py) | Exception Handling (try / except) |
| 2 | [`02_raise_and_custom_exceptions.py`](02_raise_and_custom_exceptions.py) | Raising Errors and Custom Exceptions |
| 3 | [`03_logging.py`](03_logging.py) | Logging |

---

### 1. Exception Handling (try / except)

1. **What is it?** A way to catch errors so your program doesn't crash.
2. **Why do we need it?** Users type wrong things, files go missing, APIs go down.
3. **How does it work?**
   ```python
   try:
       n = int(text)
   except ValueError:
       print("Not a number")
   ```
4. **Code example:** run [`01_try_except.py`](01_try_except.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/07_error_handling/`](../assignments/07_error_handling/).
6. **Real-world usage:** Wrap API calls in try/except so one failure doesn't stop everything.

---

### 2. Raising Errors and Custom Exceptions

1. **What is it?** raise lets YOU create an error when something is wrong. Custom exceptions are your own error types.
2. **Why do we need it?** Stop bad data early with a clear message, instead of a confusing bug later.
3. **How does it work?**
   ```python
   if rate <= 0:
       raise ValueError("rate must be > 0")
   ```
4. **Code example:** run [`02_raise_and_custom_exceptions.py`](02_raise_and_custom_exceptions.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/07_error_handling/`](../assignments/07_error_handling/).
6. **Real-world usage:** raise ValueError("learning_rate must be positive")

---

### 3. Logging

1. **What is it?** A better print() for real programs: messages with levels and timestamps.
2. **Why do we need it?** You can turn messages on/off by level and save them to a file.
3. **How does it work?**
   ```python
   logging.info("Training started")
   logging.error("Model file missing")
   ```
4. **Code example:** run [`03_logging.py`](03_logging.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/07_error_handling/`](../assignments/07_error_handling/).
6. **Real-world usage:** Production AI services log every request, warning and error.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/07_error_handling/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
