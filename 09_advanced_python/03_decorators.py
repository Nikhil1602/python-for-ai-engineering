"""
Topic: Decorators (basic understanding)
---------------------------------------
What is it?   A function that WRAPS another function to add extra behaviour,
              without changing the original function's code.
              You apply it with  @decorator_name  above a function.
Why need it?  Add logging, timing, caching, or checks to many functions easily.
Real world:   @app.get("/predict") in FastAPI, @torch.no_grad() in PyTorch,
              @functools.lru_cache for caching.

Run me:  python 03_decorators.py
"""

import time
from functools import wraps, lru_cache

# Step 1: functions can be passed around like variables
def shout(text):
    return text.upper()

my_function = shout
print(my_function("functions are objects"))


# Step 2: a simple decorator
def announce(func):
    @wraps(func)                       # keeps the original function's name
    def wrapper(*args, **kwargs):
        print(f"-> Calling {func.__name__}")
        result = func(*args, **kwargs)  # run the original function
        print(f"<- Finished {func.__name__}")
        return result
    return wrapper


@announce                              # same as: say_hi = announce(say_hi)
def say_hi(name):
    print(f"Hi, {name}!")


say_hi("Asha")


# Step 3: a useful decorator - measure how long a function takes
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f} seconds")
        return result
    return wrapper


@timer
def slow_training():
    time.sleep(0.3)                    # pretend to train a model
    return "model ready"


print(slow_training())


# Step 4: a built-in decorator for caching results
@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print("fibonacci(50) =", fibonacci(50))   # instant thanks to caching
