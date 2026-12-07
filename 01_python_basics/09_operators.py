"""
Topic: Operators and Expressions
--------------------------------
What is it?   Symbols that do something with values: + - == > and or ...
Why need it?  To calculate, compare and make decisions.
Real world:   if accuracy > 0.9 and loss < 0.1: save the model

Run me:  python 09_operators.py
"""

a = 10
b = 3

# 1) Arithmetic operators
print("Arithmetic:", a + b, a - b, a * b, a / b, a // b, a % b, a ** b)

# 2) Comparison operators -> always give True or False
print("a == b:", a == b)   # equal
print("a != b:", a != b)   # not equal
print("a > b: ", a > b)
print("a < b: ", a < b)
print("a >= 10:", a >= 10)
print("b <= 2:", b <= 2)

# 3) Logical operators: and, or, not
is_sunny = True
is_weekend = False
print("Sunny AND weekend:", is_sunny and is_weekend)   # both must be True
print("Sunny OR weekend: ", is_sunny or is_weekend)    # at least one True
print("NOT weekend:      ", not is_weekend)

# 4) Assignment operators (shortcuts)
count = 0
count += 1   # same as count = count + 1
count += 5
count *= 2   # same as count = count * 2
print("Count:", count)

# 5) Membership operators: in, not in
languages = ["python", "java", "c++"]
print("python in list?", "python" in languages)
print("rust not in list?", "rust" not in languages)

# 6) Identity operators: is, is not (checks if it's the SAME object)
value = None
print("value is None?", value is None)   # the correct way to check for None

# 7) Expressions & order of operations (like maths: brackets first)
result = 2 + 3 * 4        # 14, multiplication first
result2 = (2 + 3) * 4     # 20, brackets first
print(result, result2)

# Real-world example
accuracy = 0.93
loss = 0.08
should_save_model = accuracy > 0.9 and loss < 0.1
print("Save the model?", should_save_model)
