"""
Topic: Strings (text)
---------------------
What is it?   A string is text inside quotes: "hello"
Why need it?  Names, messages, file paths, and prompts are all strings.
Real world:   LLM prompts are strings! You build them by joining text together.

Run me:  python 05_strings.py
"""

first_name = "Ada"
last_name = 'Lovelace'

# 1) Joining strings (concatenation) with +
full_name = first_name + " " + last_name
print("Full name:", full_name)

# 2) Repeating with *
print("-" * 20)

# 3) f-strings: the easiest way to put variables inside text
age = 36
print(f"{full_name} was {age} years old.")
print(f"Next year she would be {age + 1}.")   # you can do maths inside {}
price = 49.98765
print(f"Price rounded: {price:.2f}")            # .2f = 2 decimal places

# 4) Length of a string
print("Letters in first name:", len(first_name))

# 5) Indexing: get one character. Counting starts at 0!
word = "Python"
print("First letter:", word[0])    # P
print("Last letter:", word[-1])    # n  (negative = count from the end)

# 6) Slicing: get part of a string  ->  word[start:stop]  (stop not included)
print("First 3 letters:", word[0:3])   # Pyt
print("From index 2:", word[2:])       # thon
print("Reversed:", word[::-1])         # nohtyP

# 7) Multi-line strings use triple quotes
prompt = """You are a helpful assistant.
Answer in one sentence."""
print(prompt)

# 8) Escape characters
print("Line one\nLine two")          # \n = new line
print("Tab\tseparated")              # \t = tab
print("She said \"hi\"")             # \" = quote inside quotes

# 9) Check if text is inside another text
print("Is 'thon' in 'Python'?", "thon" in word)

# Strings cannot be changed in place (they are "immutable").
# word[0] = "J"   <- this would cause an error. Make a new string instead:
new_word = "J" + word[1:]
print(new_word)
