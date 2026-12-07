"""Solutions: Control Flow - Easy (Q1-Q4)"""

# Q1. Even or odd
for n in range(1, 11):
    if n % 2 == 0:
        print(n, "is even")
    else:
        print(n, "is odd")

# Q2. Positive, negative or zero
number = -7
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# Q3. Sum 1 to 100
total = 0
for n in range(1, 101):
    total += n
print("Sum:", total)

# Q4. Multiplication table of 7
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
