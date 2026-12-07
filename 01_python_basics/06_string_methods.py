"""
Topic: String Methods
---------------------
What is it?   Built-in tools attached to every string:  text.upper(), text.split() ...
Why need it?  Cleaning and changing text is super common.
Real world:   Text preprocessing for NLP: lowercase, strip spaces, split into words.

Run me:  python 06_string_methods.py
"""

text = "   Machine Learning is FUN!   "

# Change case
print(text.lower())       # all small letters
print(text.upper())       # all capital letters
print("hello world".title())       # Hello World
print("hello world".capitalize())  # Hello world

# Remove spaces at the start and end
clean = text.strip()
print(f"[{clean}]")

# Replace part of the text
print(clean.replace("FUN", "awesome"))

# Split text into a list of words
words = clean.split()          # splits on spaces by default
print("Words:", words)

csv_line = "apple,banana,mango"
print("Fruits:", csv_line.split(","))

# Join a list of words back into one string
print(" | ".join(words))

# Find things
sentence = "data science and data engineering"
print("Count of 'data':", sentence.count("data"))
print("Position of 'science':", sentence.find("science"))   # -1 if not found
print("Starts with 'data'?", sentence.startswith("data"))
print("Ends with '.py'?", "train.py".endswith(".py"))

# Check what kind of characters a string has
print("'123'.isdigit():", "123".isdigit())
print("'abc'.isalpha():", "abc".isalpha())

# Mini real-world example: clean a messy user review
review = "  This Product is GREAT!!!  "
cleaned_review = review.strip().lower().replace("!", "")
print("Cleaned review:", cleaned_review)
