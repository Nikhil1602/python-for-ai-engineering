"""
Topic: Conditional Statements (if / elif / else)
------------------------------------------------
What is it?   Run code ONLY when a condition is True.
Why need it?  Programs need to make decisions.
Real world:   if model_confidence < 0.5: ask a human to check the prediction.

Run me:  python 01_if_else.py
"""

# 1) Simple if
temperature = 35
if temperature > 30:
    print("It's a hot day.")

# 2) if / else  -> one of two paths
age = 16
if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")

# 3) if / elif / else -> many paths. Python checks from top to bottom
#    and runs ONLY the first block whose condition is True.
marks = 78
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "F"
print(f"Marks: {marks} -> Grade: {grade}")

# 4) Combining conditions with and / or
has_ticket = True
has_id = False
if has_ticket and has_id:
    print("Enter the event.")
else:
    print("Sorry, you need both a ticket and an ID.")

# 5) Nested if (an if inside another if)
is_logged_in = True
is_admin = True
if is_logged_in:
    if is_admin:
        print("Welcome, admin!")
    else:
        print("Welcome, user!")

# 6) One-line if/else (called a "ternary" or conditional expression)
number = 7
kind = "even" if number % 2 == 0 else "odd"
print(f"{number} is {kind}")

# 7) "Truthy" checks: empty things count as False
shopping_list = []
if not shopping_list:
    print("Your shopping list is empty.")

# Real-world example: spam filter rule
email_subject = "WIN a FREE iPhone now"
if "free" in email_subject.lower() or "win" in email_subject.lower():
    print("Spam detected!")
else:
    print("Looks normal.")
