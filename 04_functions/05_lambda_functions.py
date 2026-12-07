"""
Topic: Lambda Functions
-----------------------
What is it?   A tiny, one-line, nameless function:  lambda x: x * 2
Why need it?  Handy for short operations, especially as an argument to
              sorted(), map(), filter() or pandas .apply().
Real world:   df["price"].apply(lambda p: p * 1.18)   # add tax in pandas

Run me:  python 05_lambda_functions.py
"""

# Normal function
def double(x):
    return x * 2

# Same thing as a lambda
double_lambda = lambda x: x * 2

print(double(5), double_lambda(5))

# Lambda with two inputs
add = lambda a, b: a + b
print("add(3, 4) =", add(3, 4))

# Most common use: as a sort key
students = [("Asha", 88), ("Ravi", 72), ("Meera", 95)]
by_marks = sorted(students, key=lambda student: student[1])
print("Sorted by marks:", by_marks)

by_marks_desc = sorted(students, key=lambda student: student[1], reverse=True)
print("Top student:", by_marks_desc[0])

# Sort words by length
words = ["banana", "kiwi", "apple", "fig"]
print("By length:", sorted(words, key=lambda w: len(w)))

# Find the max by a custom rule
predictions = [{"label": "cat", "score": 0.2}, {"label": "dog", "score": 0.7}]
best = max(predictions, key=lambda p: p["score"])
print("Best prediction:", best["label"])

# Tip: if your lambda gets complicated, write a normal def function instead.
