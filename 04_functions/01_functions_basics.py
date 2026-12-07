"""
Topic: Functions
----------------
What is it?   A named block of reusable code. You DEFINE it once and CALL it many times.
Why need it?  Avoid repeating code, and split big problems into small pieces.
Real world:   def preprocess(text): ...   def train_model(data): ...

Run me:  python 01_functions_basics.py
"""

# Define a function with  def name():
def say_hello():
    """Print a friendly greeting."""     # docstring: explains the function
    print("Hello from a function!")

# Call (run) the function by writing its name with ()
say_hello()
say_hello()


# A function with a parameter (an input)
def greet(name):
    print(f"Hello, {name}!")

greet("Asha")
greet("Ravi")


# A function that RETURNS a value (gives a result back)
def add(a, b):
    return a + b

result = add(3, 4)
print("3 + 4 =", result)
print("Add inside print:", add(10, 20))


# print vs return:
#   print -> shows something on screen, gives nothing back
#   return -> gives a value back so you can store/use it
def square(number):
    return number * number

total = square(3) + square(4)
print("3² + 4² =", total)


# Real-world example: a tiny text cleaning function
def clean_text(text):
    """Lowercase the text and remove extra spaces."""
    return text.strip().lower()

print(clean_text("   Hello AI World  "))

# help() shows a function's docstring
help(clean_text)
