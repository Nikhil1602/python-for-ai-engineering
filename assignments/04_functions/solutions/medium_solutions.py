"""Solutions: Functions - Medium (Q5-Q8)"""

# Q5
def describe(numbers):
    return {
        "count": len(numbers),
        "mean": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers),
    }

print(describe([4, 8, 15, 16, 23, 42]))

# Q6
def average(*numbers):
    if not numbers:          # empty tuple -> False
        return 0
    return sum(numbers) / len(numbers)

print(average(), average(5), average(1, 2, 3, 4))

# Q7
def clean(text, remove_digits=False):
    text = text.lower().strip()
    for symbol in ".,!?":
        text = text.replace(symbol, "")
    if remove_digits:
        text = "".join(ch for ch in text if not ch.isdigit())
    return text

print(clean("  Hello, World! It's 2026.  "))
print(clean("  Hello, World! It's 2026.  ", remove_digits=True))

# Q8
prices = [100, 450, 600, 1200, 300]
with_tax = list(map(lambda p: round(p * 1.18, 2), prices))
expensive = list(filter(lambda p: p > 500, with_tax))
print("With tax:", with_tax)
print("Above 500:", expensive)
