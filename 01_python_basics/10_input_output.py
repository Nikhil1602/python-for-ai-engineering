"""
Topic: User Input and Output
----------------------------
What is it?   input() reads what the user types. print() shows output.
Why need it?  To make interactive programs.
Real world:   A simple chatbot loop reads user messages with input().

Run me:  python 10_input_output.py   (then type your answers)
"""

# input() ALWAYS returns a string (text).
name = input("What is your name? ")
print("Nice to meet you,", name)

# To get a number, convert the text with int() or float().
age = int(input("How old are you? "))
print(f"In 5 years you will be {age + 5}.")

# Ask for two numbers and add them.
num1 = float(input("Enter a number: "))
num2 = float(input("Enter another number: "))
print(f"{num1} + {num2} = {num1 + num2}")

# Nicely formatted output
print("-" * 30)
print(f"{'Name':<10}{'Age':>5}")     # < left-align, > right-align
print(f"{name:<10}{age:>5}")
print("-" * 30)
