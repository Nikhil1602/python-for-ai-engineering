"""
Topic: Variables
----------------
What is it?   A variable is a NAME that stores a VALUE (like a labelled box).
Why need it?  So we can save data and use it again later.
Real world:   In AI code you store things like  learning_rate = 0.001  or  model_name = "gpt".

Run me:  python 02_variables.py
"""

# Create a variable with  name = value
name = "Asha"
age = 22
height_in_meters = 1.65
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height_in_meters)
print("Student?", is_student)

# A variable can change (that's why it's called a VARIABLE).
age = 23
print("Age next year:", age)

# You can use a variable to make a new one.
birth_year = 2026 - age
print("Born in:", birth_year)

# Assign many variables in one line.
x, y, z = 10, 20, 30
print("x, y, z =", x, y, z)

# Give the same value to many variables.
a = b = c = 0
print("a, b, c =", a, b, c)

# Swap two values (a famous Python trick).
first, second = "left", "right"
first, second = second, first
print("After swap:", first, second)

# ---------------------------------------------
# Naming rules
#   OK:      user_name, total2, _secret
#   NOT OK:  2total (starts with digit), user-name (dash), class (keyword)
# Style tip: use snake_case -> words_joined_with_underscores
# Constants (values that should not change) are written in CAPITALS:
MAX_EPOCHS = 100
print("Max epochs:", MAX_EPOCHS)
