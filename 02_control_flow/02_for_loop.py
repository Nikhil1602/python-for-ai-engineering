"""
Topic: for Loops
----------------
What is it?   Repeat code once for every item in a sequence.
Why need it?  To process many items without writing the same code again and again.
Real world:   for epoch in range(10): train the model one more time.

Run me:  python 02_for_loop.py
"""

# 1) Loop over a list
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print("I like", fruit)

# 2) Loop over a string (one character at a time)
for letter in "AI":
    print("Letter:", letter)

# 3) range() makes a sequence of numbers
for i in range(5):            # 0, 1, 2, 3, 4  (5 is NOT included)
    print("Count:", i)

for i in range(1, 6):         # 1 to 5
    print(i, "squared is", i * i)

for i in range(0, 11, 5):     # start, stop, step -> 0, 5, 10
    print("Step of 5:", i)

# 4) enumerate() gives the position AND the item
for index, fruit in enumerate(fruits):
    print(index, fruit)

# 5) Add up numbers with a loop
total = 0
for number in [10, 20, 30]:
    total += number
print("Total:", total)

# 6) Nested loops (loop inside a loop) -> multiplication table
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()   # new line after each row

# 7) Loop over a dictionary
scores = {"Asha": 90, "Ravi": 75}
for name, score in scores.items():
    print(f"{name} scored {score}")

# Real-world example: a fake training loop
for epoch in range(1, 4):
    loss = 1 / epoch          # pretend the loss goes down each epoch
    print(f"Epoch {epoch}: loss = {loss:.2f}")
