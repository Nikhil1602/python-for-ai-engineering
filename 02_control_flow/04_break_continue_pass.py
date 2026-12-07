"""
Topic: break, continue and pass
-------------------------------
What is it?   break    -> stop the loop completely
              continue -> skip to the next round of the loop
              pass     -> do nothing (a placeholder)
Why need it?  To control loops precisely.
Real world:   Skip broken data rows (continue) or stop early when the model is good (break).

Run me:  python 04_break_continue_pass.py
"""

# break: stop when we find what we're looking for
numbers = [4, 8, 15, 16, 23, 42]
for number in numbers:
    if number == 16:
        print("Found 16! Stopping.")
        break
    print("Checking", number)

# continue: skip odd numbers
for number in range(1, 8):
    if number % 2 != 0:
        continue           # jump straight to the next number
    print("Even number:", number)

# pass: a placeholder when code is required but you have nothing to write yet
for number in range(3):
    pass                   # TODO: write this later

def future_function():
    pass                   # empty function, still valid Python

# for ... else: the else runs only if the loop did NOT break
for number in [1, 3, 5]:
    if number % 2 == 0:
        print("Found an even number")
        break
else:
    print("No even number found.")

# Real-world example: skip missing values while cleaning data
raw_ages = [25, None, 31, -1, 40]
clean_ages = []
for age in raw_ages:
    if age is None or age < 0:
        continue           # skip bad data
    clean_ages.append(age)
print("Clean ages:", clean_ages)

# Real-world example: early stopping
accuracies = [0.70, 0.82, 0.91, 0.96, 0.97]
for epoch, accuracy in enumerate(accuracies, start=1):
    print(f"Epoch {epoch}: accuracy {accuracy}")
    if accuracy >= 0.95:
        print("Good enough - early stopping!")
        break
