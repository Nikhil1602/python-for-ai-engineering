"""
Topic: Comments and Indentation
-------------------------------
What is it?   Comments = notes for humans (Python ignores them).
              Indentation = spaces at the start of a line that group code into blocks.
Why need it?  Comments make code understandable. Indentation is REQUIRED in Python:
              it is how Python knows which lines belong together.
Real world:   Good comments help your team (and future you) understand AI pipelines.

Run me:  python 04_comments_and_indentation.py
"""

# This is a single-line comment. It starts with #

price = 100  # A comment can also go at the end of a line.

# Multi-line notes are usually written as several # lines,
# like this one,
# and this one.

"""
Text inside triple quotes is called a docstring.
At the top of a file or function it explains what the code does.
"""

# ---------------- Indentation ----------------
# A block starts after a line ending with a colon (:)
# Every line inside the block is indented by 4 spaces.

temperature = 32

if temperature > 30:
    # These two lines are INSIDE the if-block (indented).
    print("It's hot!")
    print("Drink water.")

# This line is NOT indented, so it always runs.
print("Have a nice day.")


def greet(name):
    # Lines inside a function are indented too.
    message = "Hello, " + name
    return message


print(greet("Meera"))

# Wrong indentation gives an IndentationError, e.g.:
# if True:
# print("oops")     <- not indented -> error
