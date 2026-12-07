"""
Topic: Type Conversion (Casting)
--------------------------------
What is it?   Changing a value from one type to another: "5" -> 5
Why need it?  input() and files give you TEXT. To do maths you must convert to numbers.
Real world:   Data from CSV files often comes as strings and must be converted.

Run me:  python 08_type_conversion.py
"""

# str -> int / float
age_text = "25"
age_number = int(age_text)
print(age_number + 5)          # 30 (maths works now)

price_text = "99.99"
price = float(price_text)
print(price * 2)

# int / float -> str  (needed when joining with + )
score = 88
message = "Your score is " + str(score)
print(message)

# float -> int  (cuts off the decimal part, it does NOT round)
print(int(7.9))      # 7
print(round(7.9))    # 8

# int -> float
print(float(3))      # 3.0

# Anything -> bool
print(bool(0), bool(1))          # False True
print(bool(""), bool("hello"))   # False True  (empty = False)
print(bool([]), bool([1, 2]))    # False True

# Convert between collections
print(list("abc"))               # ['a', 'b', 'c']
print(tuple([1, 2, 3]))          # (1, 2, 3)
print(set([1, 1, 2, 2, 3]))      # {1, 2, 3}  duplicates removed

# Careful: not every string can become a number!
# int("hello")  -> ValueError
# You'll learn to handle this safely in 07_error_handling.

# Real-world example: a row read from a CSV file is all text
row = ["Ravi", "28", "55000.50"]
name = row[0]
age = int(row[1])
salary = float(row[2])
print(f"{name} is {age} and earns {salary}")
