"""
Topic: *args, **kwargs and Unpacking (deeper look)
--------------------------------------------------
What is it?   * and ** "unpack" lists and dictionaries.
Why need it?  You'll see these everywhere in AI library code and docs.
Real world:   model = SomeModel(**config)     plt.plot(*point)

Run me:  python 05_args_kwargs_unpacking.py
"""

# Unpacking into variables
first, *middle, last = [1, 2, 3, 4, 5]
print("first:", first, "middle:", middle, "last:", last)

# Merge lists and dicts
list_a, list_b = [1, 2], [3, 4]
print("Merged list:", [*list_a, *list_b])

base = {"epochs": 10, "lr": 0.01}
override = {"lr": 0.001}
print("Merged dict:", {**base, **override})


# A function that accepts anything and passes it along
def log_and_call(func, *args, **kwargs):
    print(f"Calling {func.__name__} with args={args} kwargs={kwargs}")
    return func(*args, **kwargs)


def build_model(name, layers=2, dropout=0.1):
    return f"Model {name}: {layers} layers, dropout={dropout}"


print(log_and_call(build_model, "tiny", layers=4))

config = {"name": "big", "layers": 12, "dropout": 0.3}
print(build_model(**config))
