"""Solutions: Advanced Python (Q1-Q9)"""

import time
from contextlib import contextmanager
from functools import wraps
from itertools import islice
from pathlib import Path

# Q1
def even_numbers(limit):
    for n in range(0, limit + 1, 2):
        yield n

print(list(even_numbers(10)))

# Q2
print("Sum of squares:", sum(n * n for n in range(1, 1001)))

# Q3
it = iter(["a", "b", "c"])
print(next(it), next(it), next(it))

# Q4
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield line

sample = Path(__file__).parent / "sample.txt"
sample.write_text("first line\n\n  second line  \nthird line\n", encoding="utf-8")
for line in read_lines(sample):
    print("Line:", line)

# Q5
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper

@timer
def big_sum():
    return sum(range(2_000_000))

print("Big sum:", big_sum())

# Q6
@contextmanager
def announce(task):
    print(f"Start {task}")
    yield
    print(f"End {task}")

with announce("cleaning data"):
    print("...working...")

# Q7
def batches(data, size):
    for start in range(0, len(data), size):
        yield data[start:start + size]

for batch in batches(list(range(10)), 3):
    print("Batch:", batch)

# Q8
def retry(times=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    print(f"Attempt {attempt} failed: {error}")
            raise RuntimeError("All attempts failed")
        return wrapper
    return decorator

calls = {"n": 0}

@retry(times=3)
def unstable():
    calls["n"] += 1
    if calls["n"] < 2:
        raise TimeoutError("timeout")
    return "worked on attempt " + str(calls["n"])

print(unstable())

# Q9
def fibonacci():
    a, b = 0, 1
    while True:            # infinite! only safe because we take a limited slice
        yield a
        a, b = b, a + b

print(list(islice(fibonacci(), 15)))
