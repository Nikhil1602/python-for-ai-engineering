# Control Flow

Make decisions with `if` and repeat work with loops.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 02_control_flow
python 01_if_else.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_if_else.py`](01_if_else.py) | Conditional Statements (if / elif / else) |
| 2 | [`02_for_loop.py`](02_for_loop.py) | for Loops |
| 3 | [`03_while_loop.py`](03_while_loop.py) | while Loops |
| 4 | [`04_break_continue_pass.py`](04_break_continue_pass.py) | break, continue and pass |
| 5 | [`05_match_case.py`](05_match_case.py) | match / case  (Python 3.10+) |

---

### 1. Conditional Statements (if / elif / else)

1. **What is it?** Run code ONLY when a condition is True.
2. **Why do we need it?** Programs need to make decisions.
3. **How does it work?**
   ```python
   if marks >= 90:
       grade = "A"
   elif marks >= 75:
       grade = "B"
   else:
       grade = "C"
   ```
4. **Code example:** run [`01_if_else.py`](01_if_else.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/02_control_flow/`](../assignments/02_control_flow/).
6. **Real-world usage:** if model_confidence < 0.5: ask a human to check the prediction.

---

### 2. for Loops

1. **What is it?** Repeat code once for every item in a sequence.
2. **Why do we need it?** To process many items without writing the same code again and again.
3. **How does it work?**
   ```python
   for epoch in range(1, 4):
       print("Epoch", epoch)
   ```
4. **Code example:** run [`02_for_loop.py`](02_for_loop.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/02_control_flow/`](../assignments/02_control_flow/).
6. **Real-world usage:** for epoch in range(10): train the model one more time.

---

### 3. while Loops

1. **What is it?** Repeat code AS LONG AS a condition is True.
2. **Why do we need it?** When you don't know in advance how many times to repeat.
3. **How does it work?**
   ```python
   while loss > 0.1:
       loss = loss * 0.7
   ```
4. **Code example:** run [`03_while_loop.py`](03_while_loop.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/02_control_flow/`](../assignments/02_control_flow/).
6. **Real-world usage:** Keep training while the loss is still too high.

---

### 4. break, continue and pass

1. **What is it?** break    -> stop the loop completely continue -> skip to the next round of the loop pass     -> do nothing (a placeholder)
2. **Why do we need it?** To control loops precisely.
3. **How does it work?**
   ```python
   for x in data:
       if x is None:
           continue   # skip
       if x == "stop":
           break      # exit loop
   ```
4. **Code example:** run [`04_break_continue_pass.py`](04_break_continue_pass.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/02_control_flow/`](../assignments/02_control_flow/).
6. **Real-world usage:** Skip broken data rows (continue) or stop early when the model is good (break).

---

### 5. match / case  (Python 3.10+)

1. **What is it?** A clean way to compare one value against many options.
2. **Why do we need it?** Easier to read than a long chain of if/elif.
3. **How does it work?**
   ```python
   match command:
       case "start": ...
       case _: ...
   ```
4. **Code example:** run [`05_match_case.py`](05_match_case.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/02_control_flow/`](../assignments/02_control_flow/).
6. **Real-world usage:** Choosing which model or command to run based on a user's choice.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/02_control_flow/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
