"""
Topic: Lists
------------
What is it?   An ORDERED, CHANGEABLE collection of items:  [1, 2, 3]
Why need it?  To store many values in one variable.
Real world:   A list of training losses, a list of file names, a batch of predictions.

Run me:  python 01_lists.py
"""

# Create a list with square brackets
colors = ["red", "green", "blue"]
numbers = [5, 2, 9, 1]
mixed = ["Asha", 25, True, 4.5]     # a list can hold different types
empty = []

print(colors, numbers, mixed, empty)

# Access items by index (starts at 0)
print("First color:", colors[0])
print("Last color:", colors[-1])

# Slicing works like strings
print("First two:", colors[0:2])

# Change an item (lists are mutable = changeable)
colors[1] = "yellow"
print("After change:", colors)

# Add items
colors.append("purple")          # add to the end
colors.insert(0, "black")        # add at a position
print("After adding:", colors)

# Remove items
colors.remove("yellow")          # remove by value
last = colors.pop()              # remove the last item and return it
print("Popped:", last, "| Now:", colors)

# Useful functions and methods
print("Length:", len(numbers))
print("Max / Min / Sum:", max(numbers), min(numbers), sum(numbers))
print("Sorted copy:", sorted(numbers))   # original list unchanged
numbers.sort()                           # sorts the list itself
print("Sorted in place:", numbers)
numbers.reverse()
print("Reversed:", numbers)
print("Index of 9:", numbers.index(9))
print("Is 2 in list?", 2 in numbers)

# Join two lists
all_items = [1, 2] + [3, 4]
print("Joined:", all_items)

# Copy a list (important! b = a does NOT copy)
original = [1, 2, 3]
copy = original.copy()
copy.append(4)
print("Original:", original, "| Copy:", copy)

# Loop over a list
for color in colors:
    print("Color:", color)

# Real-world example: average loss from training
losses = [0.9, 0.7, 0.5, 0.4]
average_loss = sum(losses) / len(losses)
print(f"Average loss: {average_loss:.2f}")
