"""
Topic: Exception Handling (try / except)
----------------------------------------
What is it?   A way to catch errors so your program doesn't crash.
Why need it?  Users type wrong things, files go missing, APIs go down.
Real world:   Wrap API calls in try/except so one failure doesn't stop everything.

Run me:  python 01_try_except.py
"""

# Without try/except this line would crash the program:
#   int("hello")  -> ValueError

# 1) Basic try / except
try:
    number = int("hello")
except ValueError:
    print("That was not a valid number!")

# 2) Catch different errors separately
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("You can't divide by zero.")
        return None
    except TypeError:
        print("Please use numbers only.")
        return None

print(divide(10, 2))
print(divide(10, 0))
print(divide(10, "x"))

# 3) Get the error message with  "as error"
try:
    items = [1, 2, 3]
    print(items[10])
except IndexError as error:
    print("Error message:", error)

# 4) else and finally
#    else    -> runs if NO error happened
#    finally -> ALWAYS runs (good for cleanup)
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Division failed.")
else:
    print("Division worked, result =", result)
finally:
    print("This always runs.")

# 5) Missing file
try:
    with open("this_file_does_not_exist.txt") as f:
        f.read()
except FileNotFoundError:
    print("File not found - please check the path.")

# 6) Missing dictionary key
config = {"epochs": 10}
try:
    print(config["learning_rate"])
except KeyError as error:
    print("Missing setting:", error)

# Real-world example: safely convert messy data
raw_values = ["10", "20", "abc", "40", ""]
clean_values = []
for value in raw_values:
    try:
        clean_values.append(int(value))
    except ValueError:
        print(f"Skipping bad value: {value!r}")
print("Clean values:", clean_values)

# Common errors to know:
#   ValueError, TypeError, KeyError, IndexError, ZeroDivisionError,
#   FileNotFoundError, NameError, AttributeError, ImportError
