"""
Topic: Recursion
----------------
What is it?   A function that calls ITSELF to solve a smaller version of the problem.
Why need it?  Some problems (trees, folders, nested data) are naturally recursive.
Real world:   Walking through nested JSON or folder structures; decision trees.

Every recursive function needs:
  1. A BASE CASE  -> when to stop
  2. A RECURSIVE CASE -> call itself with a smaller problem

Run me:  python 07_recursion.py
"""

def countdown(n):
    if n == 0:                # base case
        print("Go!")
        return
    print(n)
    countdown(n - 1)          # recursive case

countdown(3)


def factorial(n):
    """5! = 5 * 4 * 3 * 2 * 1"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("5! =", factorial(5))


# Real-world example: count all values inside nested data
def count_items(data):
    if isinstance(data, list):
        return sum(count_items(item) for item in data)
    return 1

nested = [1, [2, 3], [4, [5, 6]]]
print("Total items in nested list:", count_items(nested))
