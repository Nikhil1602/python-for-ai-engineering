"""
Topic: Your First Python Program
--------------------------------
What is it?   A program that prints a message on the screen.
Why need it?  print() is how you SEE what your code is doing.
Real world:   Engineers use print() all the time to check values while debugging.

Run me:  python 01_hello_world.py
"""

# print() shows text on the screen.
# Text must be inside quotes: "double" or 'single' both work.
print("Hello, World!")
print('Welcome to Python for AI Engineering!')

# You can print numbers too (no quotes needed).
print(2026)

# You can print many things at once, separated by commas.
# Python puts a space between them automatically.
print("I am learning", "Python", "today")

# An empty print() gives an empty line.
print()

# Python can also do maths inside print().
print("2 + 3 =", 2 + 3)

# sep changes what goes BETWEEN items, end changes what goes at the END.
print("2026", "12", "07", sep="-")      # 2026-12-07
print("Loading", end="...")             # no new line after this
print("done!")
