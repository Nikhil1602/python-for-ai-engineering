"""
Topic: Numbers
--------------
What is it?   Python has int (whole numbers) and float (decimal numbers).
Why need it?  All of AI is maths: scores, losses, probabilities, weights.
Real world:   accuracy = correct / total  -> a float like 0.92

Run me:  python 07_numbers.py
"""

apples = 7          # int
price = 12.5        # float

print("Total price:", apples * price)

# Basic maths
print("10 + 3  =", 10 + 3)
print("10 - 3  =", 10 - 3)
print("10 * 3  =", 10 * 3)
print("10 / 3  =", 10 / 3)     # normal division -> always a float
print("10 // 3 =", 10 // 3)    # floor division -> drops the decimal part
print("10 % 3  =", 10 % 3)     # remainder (modulus)
print("2 ** 3  =", 2 ** 3)     # power: 2 to the power 3

# Useful built-in functions
print("abs(-5)        =", abs(-5))
print("round(3.14159, 2) =", round(3.14159, 2))
print("max(4, 9, 2)   =", max(4, 9, 2))
print("min(4, 9, 2)   =", min(4, 9, 2))
print("sum([1, 2, 3]) =", sum([1, 2, 3]))

# The math module has more tools
import math

print("Square root of 16:", math.sqrt(16))
print("Pi:", math.pi)
print("Round up 4.2:", math.ceil(4.2))
print("Round down 4.8:", math.floor(4.8))
print("e^1 =", math.exp(1))      # used in the sigmoid / softmax functions in AI

# Big numbers can use _ for readability
one_million = 1_000_000
print("One million:", one_million)

# Real-world example: model accuracy
correct_predictions = 92
total_predictions = 100
accuracy = correct_predictions / total_predictions
print(f"Accuracy: {accuracy:.0%}")   # shows as a percentage -> 92%

# Floats are not always exact (computers store them in binary)
print("0.1 + 0.2 =", 0.1 + 0.2)              # 0.30000000000000004
print("Rounded:", round(0.1 + 0.2, 2))
