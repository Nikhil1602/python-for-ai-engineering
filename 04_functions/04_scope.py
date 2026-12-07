"""
Topic: Variable Scope
---------------------
What is it?   WHERE a variable can be used.
              Local  -> created inside a function, only lives there.
              Global -> created outside functions, visible everywhere.
Why need it?  To avoid confusing bugs when names clash.
Real world:   Keep settings as global CONSTANTS, keep working values local.

Run me:  python 04_scope.py
"""

MODEL_NAME = "my-model"      # global constant

def show_model():
    # We can READ a global variable inside a function
    print("Using model:", MODEL_NAME)

show_model()


def calculate():
    result = 10 * 2          # local variable
    print("Inside function, result =", result)

calculate()
# print(result)  -> NameError: result only exists inside calculate()


# Same name, different variables
count = 100                  # global

def counter():
    count = 1                # local, a DIFFERENT variable
    print("Local count:", count)

counter()
print("Global count is still:", count)


# Changing a global with the 'global' keyword (use rarely!)
total_requests = 0

def handle_request():
    global total_requests
    total_requests += 1

handle_request()
handle_request()
print("Total requests:", total_requests)

# Better style: pass values in and return results out
def increase(value):
    return value + 1

score = 5
score = increase(score)
print("Score:", score)
