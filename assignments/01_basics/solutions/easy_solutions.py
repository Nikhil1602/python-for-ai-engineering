"""Solutions: Python Basics - Easy (Q1-Q4)"""

# Q1. About me
name = "Asha"
age = 22
city = "Pune"
favourite_language = "Python"
print(f"I am {name}, {age} years old, from {city}. I love {favourite_language}!")

# Q2. Type detective
values = ["hello", 42, 3.14, True, None]
for value in values:
    print(value, "->", type(value))

# Q3. Rectangle
length = 12
width = 5
print("Area:", length * width)
print("Perimeter:", 2 * (length + width))

# Q4. Shout and whisper
text = "  Hello Python  "
print(f"[{text.strip()}]")
print(text.strip().upper())
print(text.strip().lower())
