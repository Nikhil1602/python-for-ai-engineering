"""
Topic: Parameters and Arguments
-------------------------------
What is it?   Parameters = names in the function definition.
              Arguments  = actual values you pass when calling.
Why need it?  To make one function work with many different inputs.
Real world:   train(model, epochs=10, learning_rate=0.001)

Run me:  python 02_parameters_and_arguments.py
"""

# 1) Positional arguments: order matters
def describe_pet(animal, name):
    print(f"I have a {animal} named {name}.")

describe_pet("dog", "Bruno")

# 2) Keyword arguments: order doesn't matter
describe_pet(name="Kitty", animal="cat")

# 3) Default values: used when no argument is given
def train(epochs=5, learning_rate=0.01):
    print(f"Training for {epochs} epochs with lr={learning_rate}")

train()                        # uses both defaults
train(epochs=20)               # change only one
train(10, 0.001)               # positional

# 4) *args: accept ANY number of positional arguments (comes as a tuple)
def add_all(*numbers):
    print("Received:", numbers)
    return sum(numbers)

print("Sum:", add_all(1, 2, 3, 4))

# 5) **kwargs: accept ANY number of keyword arguments (comes as a dict)
def print_settings(**settings):
    for key, value in settings.items():
        print(f"  {key}: {value}")

print("Settings:")
print_settings(model="tiny", batch_size=32, shuffle=True)

# 6) Unpacking a list/dict into arguments
values = [3, 7]
def multiply(a, b):
    return a * b
print("Multiply with *:", multiply(*values))

config = {"epochs": 3, "learning_rate": 0.1}
train(**config)

# Careful! Never use a list as a default value (it is shared between calls).
# Use None instead:
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add_item("apple"))
print(add_item("banana"))   # fresh list, as expected
