"""Solutions: Functions - Easy (Q1-Q4)"""

# Q1
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Asha"))
print(greet("Ravi", "Good morning"))

# Q2
def max_of_three(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest

print("Max:", max_of_three(4, 19, 7))

# Q3
def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

print("Level?", is_palindrome("Level"), "| Python?", is_palindrome("Python"))

# Q4
items = [("pen", 10), ("bag", 799), ("book", 250)]
print(sorted(items, key=lambda item: item[1]))
