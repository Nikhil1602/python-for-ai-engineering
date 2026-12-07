"""Solutions: Data Structures - Challenging (Q9-Q11)"""

# Q9. Inventory manager
inventory = {"apples": 10, "bananas": 3, "milk": 6}

def add_stock(item, amount):
    inventory[item] = inventory.get(item, 0) + amount

def remove_stock(item, amount):
    current = inventory.get(item, 0)
    inventory[item] = max(0, current - amount)    # never below zero

add_stock("bread", 4)
remove_stock("milk", 2)
remove_stock("bananas", 10)
print("Inventory:", inventory)
low_stock = [item for item, qty in inventory.items() if qty < 5]
print("Low stock:", low_stock)

# Q10. Matrix transpose without NumPy
matrix = [[1, 2, 3], [4, 5, 6]]
transposed = []
for col in range(len(matrix[0])):
    new_row = []
    for row in range(len(matrix)):
        new_row.append(matrix[row][col])
    transposed.append(new_row)
print("Transposed:", transposed)
# One-liner: [list(row) for row in zip(*matrix)]

# Q11. Group by label
examples = [
    ("I love this", "positive"),
    ("Terrible service", "negative"),
    ("Great value", "positive"),
    ("It's okay", "neutral"),
    ("Not good", "negative"),
    ("Amazing!", "positive"),
]
grouped = {}
for text, label in examples:
    grouped.setdefault(label, []).append(text)   # create list if missing, then add
for label, texts in grouped.items():
    print(f"{label}: {len(texts)} examples -> {texts}")
