"""
Topic: Data Types
-----------------
What is it?   Every value has a TYPE: text, whole number, decimal, True/False ...
Why need it?  The type decides what you can do with a value (you can add numbers,
              but you can't add a number to text without converting it).
Real world:   ML data has types too: ages are int, prices are float, labels are str.

Run me:  python 03_data_types.py
"""

# The basic types
text = "Python"            # str   -> text
whole_number = 42          # int   -> whole numbers
decimal_number = 3.14      # float -> numbers with a decimal point
is_ready = False           # bool  -> True or False
nothing = None             # NoneType -> "no value yet"

# type() tells you the type of any value.
print(text, "->", type(text))
print(whole_number, "->", type(whole_number))
print(decimal_number, "->", type(decimal_number))
print(is_ready, "->", type(is_ready))
print(nothing, "->", type(nothing))

# Collection types (you will study them in detail in 03_data_structures)
fruits = ["apple", "banana"]          # list  -> ordered, changeable
point = (3, 4)                        # tuple -> ordered, NOT changeable
unique_ids = {1, 2, 3}                # set   -> no duplicates
person = {"name": "Ravi", "age": 30}  # dict  -> key: value pairs

print(fruits, "->", type(fruits))
print(point, "->", type(point))
print(unique_ids, "->", type(unique_ids))
print(person, "->", type(person))

# isinstance() checks if a value is a certain type. Returns True/False.
print("Is 42 an int?", isinstance(42, int))
print("Is 'hi' a float?", isinstance("hi", float))
