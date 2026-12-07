"""
Topic: Sets
-----------
What is it?   An UNORDERED collection with NO DUPLICATES:  {1, 2, 3}
Why need it?  Remove duplicates fast and compare groups.
Real world:   Find the unique words in a text (the "vocabulary" in NLP).

Run me:  python 03_sets.py
"""

numbers = {1, 2, 2, 3, 3, 3}
print("Set removes duplicates:", numbers)     # {1, 2, 3}

empty_set = set()      # NOTE: {} creates an empty DICT, not a set

# Add and remove
numbers.add(4)
numbers.discard(1)     # no error if the item is missing
print("After add/discard:", numbers)

# Fast membership check
print("Is 3 in the set?", 3 in numbers)

# Set operations
python_devs = {"Asha", "Ravi", "Meera"}
ai_devs = {"Ravi", "Meera", "John"}

print("Union (either group):       ", python_devs | ai_devs)
print("Intersection (both groups):  ", python_devs & ai_devs)
print("Difference (only Python):    ", python_devs - ai_devs)
print("Symmetric diff (only one):   ", python_devs ^ ai_devs)

# Real-world example: vocabulary of a sentence
sentence = "the cat sat on the mat the end"
vocabulary = set(sentence.split())
print("Unique words:", sorted(vocabulary))
print("Vocabulary size:", len(vocabulary))

# Remove duplicates from a list (order may change)
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique_emails = list(set(emails))
print("Unique emails:", unique_emails)
