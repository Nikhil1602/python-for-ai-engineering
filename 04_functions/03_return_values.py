"""
Topic: Return Values
--------------------
What is it?   return sends a result back from a function and ends the function.
Why need it?  So other parts of the program can use the result.
Real world:   predictions = model_predict(data)

Run me:  python 03_return_values.py
"""

# Return one value
def area_of_rectangle(width, height):
    return width * height

print("Area:", area_of_rectangle(4, 5))

# Return several values (they come back as a tuple)
def stats(numbers):
    average = sum(numbers) / len(numbers)
    return min(numbers), max(numbers), average

low, high, avg = stats([4, 8, 15, 16, 23, 42])
print(f"Low={low}, High={high}, Average={avg:.2f}")

# Return early: the function stops at the first return
def check_age(age):
    if age < 0:
        return "Invalid age"
    if age < 18:
        return "Minor"
    return "Adult"

for a in [-3, 12, 30]:
    print(a, "->", check_age(a))

# A function without return gives back None
def just_print():
    print("I only print.")

value = just_print()
print("Returned value:", value)

# Return a boolean -> great for checks
def is_valid_email(email):
    return "@" in email and "." in email

print("Valid email?", is_valid_email("asha@example.com"))
print("Valid email?", is_valid_email("not-an-email"))

# Real-world example: a function that returns a dictionary
def evaluate(correct, total):
    accuracy = correct / total
    return {"correct": correct, "total": total, "accuracy": round(accuracy, 3)}

print(evaluate(87, 100))
