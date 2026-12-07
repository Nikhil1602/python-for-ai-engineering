"""
Topic: map(), filter(), zip() and enumerate()
---------------------------------------------
What is it?   Built-in helpers for working with sequences.
              map    -> apply a function to every item
              filter -> keep only items that pass a test
              zip    -> pair items from two (or more) lists
Why need it?  Common data-processing patterns in a few words.
Real world:   zip(features, labels) pairs inputs with their correct answers.

Run me:  python 06_map_filter_zip.py
"""

numbers = [1, 2, 3, 4, 5]

# map: apply a function to every item (wrap in list() to see the result)
squared = list(map(lambda n: n ** 2, numbers))
print("Squared:", squared)

as_text = list(map(str, numbers))
print("As text:", as_text)

# filter: keep items where the function returns True
big_numbers = list(filter(lambda n: n > 2, numbers))
print("Bigger than 2:", big_numbers)

# zip: walk through two lists side by side
names = ["Asha", "Ravi", "Meera"]
scores = [88, 72, 95]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# zip into a dictionary
score_book = dict(zip(names, scores))
print("Score book:", score_book)

# enumerate: get a counter with each item (start=1 to count from 1)
for rank, name in enumerate(names, start=1):
    print(rank, name)

# Real-world example: pair features with labels
features = [[5.1, 3.5], [6.2, 2.9], [5.9, 3.0]]
labels = ["setosa", "versicolor", "virginica"]
for x, y in zip(features, labels):
    print("Input:", x, "-> Label:", y)

# Note: list comprehensions often do the same job as map/filter
print([n ** 2 for n in numbers if n > 2])
