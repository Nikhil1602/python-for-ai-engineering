"""
Topic: Tuples
-------------
What is it?   An ORDERED collection that CANNOT be changed:  (1, 2, 3)
Why need it?  For data that should stay fixed, like coordinates or settings.
Real world:   Image shapes are tuples:  (height, width, channels) = (224, 224, 3)

Run me:  python 02_tuples.py
"""

point = (3, 4)
image_shape = (224, 224, 3)
single_item = (5,)        # a one-item tuple NEEDS a comma

print(point, image_shape, single_item)

# Access items like a list
print("x =", point[0], "y =", point[1])
print("Channels:", image_shape[-1])

# Tuples cannot be changed:
# point[0] = 10   -> TypeError

# Unpacking: put each item into its own variable
height, width, channels = image_shape
print(f"Height {height}, Width {width}, Channels {channels}")

# Useful methods
grades = ("A", "B", "A", "C")
print("Count of A:", grades.count("A"))
print("Index of C:", grades.index("C"))
print("Length:", len(grades))

# Functions can return several values as a tuple
def min_and_max(values):
    return min(values), max(values)

low, high = min_and_max([4, 9, 1, 7])
print("Low:", low, "High:", high)

# Convert between list and tuple
as_list = list(point)
as_list.append(5)
print("As list:", as_list, "| Back to tuple:", tuple(as_list))
