"""
Topic: Raising Errors and Custom Exceptions
-------------------------------------------
What is it?   raise lets YOU create an error when something is wrong.
              Custom exceptions are your own error types.
Why need it?  Stop bad data early with a clear message, instead of a confusing bug later.
Real world:   raise ValueError("learning_rate must be positive")

Run me:  python 02_raise_and_custom_exceptions.py
"""

# 1) Raise a built-in error
def set_learning_rate(rate):
    if rate <= 0:
        raise ValueError("learning_rate must be greater than 0")
    print("Learning rate set to", rate)

set_learning_rate(0.01)
try:
    set_learning_rate(-1)
except ValueError as error:
    print("Caught:", error)


# 2) Create your own exception by inheriting from Exception
class InsufficientBalanceError(Exception):
    """Raised when someone tries to withdraw too much money."""
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(f"Cannot withdraw {amount}, balance is only {balance}")
    return balance - amount


try:
    print("New balance:", withdraw(100, 30))
    print("New balance:", withdraw(100, 500))
except InsufficientBalanceError as error:
    print("Caught:", error)


# 3) Real-world example: validate a dataset row
class InvalidDataError(Exception):
    pass


def validate_row(row):
    if "label" not in row:
        raise InvalidDataError(f"Row is missing a label: {row}")
    if not 0 <= row["age"] <= 120:
        raise InvalidDataError(f"Unrealistic age: {row['age']}")
    return True


rows = [{"age": 30, "label": "yes"}, {"age": 200, "label": "no"}, {"age": 40}]
for row in rows:
    try:
        validate_row(row)
        print("Valid:", row)
    except InvalidDataError as error:
        print("Invalid:", error)
