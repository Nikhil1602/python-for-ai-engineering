# Assignments: Error Handling
Lessons: `07_error_handling/`

## 🟢 Easy
1. **Safe division** – Write `safe_divide(a, b)` that returns `None` and prints a friendly message if `b` is 0.
2. **Safe number input** – Convert each item of `["12", "abc", "7.5", ""]` to a float. Skip the bad ones with `try/except` and print the good ones.
3. **Missing key** – Try to read `config["batch_size"]` from a dict that doesn't have it. Catch the `KeyError` and use a default of 32.

## 🟡 Medium
4. **Validate age** – Write `set_age(age)` that `raise`s a `ValueError` if age is not between 0 and 120. Call it with valid and invalid values inside `try/except`.
5. **finally** – Write code that opens a (missing) file inside `try`, catches `FileNotFoundError`, and prints "Done" in a `finally` block.

## 🔴 Challenging
6. **Custom exception** – Create `ModelNotTrainedError`. Write a class `SimpleModel` with `train()` and `predict()`. `predict()` must raise `ModelNotTrainedError` if `train()` hasn't been called yet.
7. **Retry** – Write `call_with_retry(func, retries=3)` that calls `func()`, and if it raises an exception, tries again up to `retries` times, logging each failure with the `logging` module. Test it with a function that fails twice and then succeeds.

### 🤖 AI connection
Q7 is exactly how production code handles flaky LLM/API calls (rate limits, timeouts).
