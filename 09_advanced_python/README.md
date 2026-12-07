# Advanced Python

Iterators, generators, decorators and context managers - patterns you'll see in every AI codebase.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 09_advanced_python
python 01_iterators.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_iterators.py`](01_iterators.py) | Iterators |
| 2 | [`02_generators.py`](02_generators.py) | Generators |
| 3 | [`03_decorators.py`](03_decorators.py) | Decorators (basic understanding) |
| 4 | [`04_context_managers.py`](04_context_managers.py) | Context Managers (the "with" statement) |
| 5 | [`05_args_kwargs_unpacking.py`](05_args_kwargs_unpacking.py) | *args, **kwargs and Unpacking (deeper look) |

---

### 1. Iterators

1. **What is it?** An object you can step through ONE item at a time with next(). Lists, strings, files and dicts are all "iterable".
2. **Why do we need it?** It's how for-loops work behind the scenes, and it lets you handle data one piece at a time.
3. **How does it work?**
   ```python
   it = iter([1, 2, 3])
   next(it)   # 1
   ```
4. **Code example:** run [`01_iterators.py`](01_iterators.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/09_advanced_python/`](../assignments/09_advanced_python/).
6. **Real-world usage:** DataLoaders in PyTorch are iterators that give one batch at a time.

---

### 2. Generators

1. **What is it?** A function that uses  yield  to give values one at a time. It's the EASY way to make an iterator.
2. **Why do we need it?** Saves memory: values are created only when needed, instead of building a giant list all at once.
3. **How does it work?**
   ```python
   def batches(data, size):
       for i in range(0, len(data), size):
           yield data[i:i + size]
   ```
4. **Code example:** run [`02_generators.py`](02_generators.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/09_advanced_python/`](../assignments/09_advanced_python/).
6. **Real-world usage:** Reading a huge dataset line by line; streaming LLM responses token by token.

---

### 3. Decorators (basic understanding)

1. **What is it?** A function that WRAPS another function to add extra behaviour, without changing the original function's code. You apply it with  @decorator_name  above a function.
2. **Why do we need it?** Add logging, timing, caching, or checks to many functions easily.
3. **How does it work?**
   ```python
   @timer
   def train(): ...
   ```
4. **Code example:** run [`03_decorators.py`](03_decorators.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/09_advanced_python/`](../assignments/09_advanced_python/).
6. **Real-world usage:** @app.get("/predict") in FastAPI, @torch.no_grad() in PyTorch, @functools.lru_cache for caching.

---

### 4. Context Managers (the "with" statement)

1. **What is it?** Something that sets up a resource and ALWAYS cleans it up afterwards.
2. **Why do we need it?** Prevents forgetting to close files, connections, etc. - even if an error happens.
3. **How does it work?**
   ```python
   with open("file.txt") as f:
       ...   # file closed automatically
   ```
4. **Code example:** run [`04_context_managers.py`](04_context_managers.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/09_advanced_python/`](../assignments/09_advanced_python/).
6. **Real-world usage:** with open(...) as f:     with torch.no_grad():     with db.connect() as conn:

---

### 5. *args, **kwargs and Unpacking (deeper look)

1. **What is it?** * and ** "unpack" lists and dictionaries.
2. **Why do we need it?** You'll see these everywhere in AI library code and docs.
3. **How does it work?**
   ```python
   model = build_model(**config)
   first, *rest = [1, 2, 3]
   ```
4. **Code example:** run [`05_args_kwargs_unpacking.py`](05_args_kwargs_unpacking.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/09_advanced_python/`](../assignments/09_advanced_python/).
6. **Real-world usage:** model = SomeModel(**config)     plt.plot(*point)

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/09_advanced_python/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
