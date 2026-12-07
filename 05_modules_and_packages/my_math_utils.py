"""
This is OUR OWN module.
Other files in this folder can use it with:  import my_math_utils
"""

PI = 3.14159


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def circle_area(radius):
    """Return the area of a circle."""
    return PI * radius ** 2


# This block runs ONLY when you run this file directly:
#     python my_math_utils.py
# It does NOT run when another file imports this module.
if __name__ == "__main__":
    print("Testing my_math_utils...")
    print("add(2, 3) =", add(2, 3))
    print("circle_area(1) =", circle_area(1))
