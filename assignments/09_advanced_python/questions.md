# Assignments: Advanced Python
Lessons: `09_advanced_python/`

## 🟢 Easy
1. **Generator** – Write a generator `even_numbers(limit)` that yields even numbers up to `limit`.
2. **Generator expression** – Use a generator expression to find the sum of squares from 1 to 1,000.
3. **iter / next** – Make an iterator from `["a", "b", "c"]` and get the items with `next()`.

## 🟡 Medium
4. **File line generator** – Write a generator `read_lines(path)` that yields one stripped, non-empty line at a time.
5. **Timer decorator** – Write a `@timer` decorator and use it on a function that sums a big range.
6. **Context manager** – Use `@contextmanager` to make `with announce("task"):` that prints "Start task" and "End task".

## 🔴 Challenging
7. **Batch generator** – Write `batches(data, size)` that yields lists of `size` items; the last batch can be smaller. Test with 10 items and size 3.
8. **Retry decorator** – Write a decorator `@retry(times=3)` that re-runs a function if it raises an error. *(Hint: a decorator that takes arguments needs three nested functions.)*
9. **Fibonacci generator** – An infinite generator of Fibonacci numbers; print the first 15 using `itertools.islice`.

### 🤖 AI connection
Q7 is how training data is fed to models in batches. Q8 is used around API calls.
