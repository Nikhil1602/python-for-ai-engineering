"""
Topic: List (and Dict/Set) Comprehensions
-----------------------------------------
What is it?   A short, one-line way to build a new list from another list.
Why need it?  Less code, easy to read once you know the pattern.
Real world:   Cleaning a list of texts, or normalising a list of numbers.

Pattern:   [ expression   for item in collection   if condition ]

Run me:  python 06_list_comprehensions.py
"""

numbers = [1, 2, 3, 4, 5, 6]

# The long way
squares_long = []
for n in numbers:
    squares_long.append(n * n)

# The comprehension way (same result!)
squares = [n * n for n in numbers]
print("Squares:", squares_long, squares)

# With a condition (filter)
evens = [n for n in numbers if n % 2 == 0]
print("Evens:", evens)

# With if/else (transform every item)
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print("Labels:", labels)

# Work with strings
words = ["  Hello ", "WORLD  ", " Python"]
clean_words = [w.strip().lower() for w in words]
print("Clean words:", clean_words)

# Dictionary comprehension
word_lengths = {w: len(w) for w in clean_words}
print("Word lengths:", word_lengths)

# Set comprehension
unique_first_letters = {w[0] for w in ["apple", "avocado", "banana"]}
print("Unique first letters:", unique_first_letters)

# Real-world example: min-max normalisation (scale values to 0..1)
prices = [100, 250, 400, 550]
low, high = min(prices), max(prices)
normalised = [(p - low) / (high - low) for p in prices]
print("Normalised prices:", normalised)

# Tip: if a comprehension gets hard to read, use a normal for loop instead.
