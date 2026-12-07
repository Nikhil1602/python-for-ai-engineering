"""Solutions: Error Handling (Q1-Q7)"""

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")

# Q1
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        return None

print(safe_divide(10, 2), safe_divide(5, 0))

# Q2
good = []
for item in ["12", "abc", "7.5", ""]:
    try:
        good.append(float(item))
    except ValueError:
        print(f"Skipping {item!r}")
print("Good numbers:", good)

# Q3
config = {"epochs": 10}
try:
    batch_size = config["batch_size"]
except KeyError:
    batch_size = 32
print("Batch size:", batch_size)

# Q4
def set_age(age):
    if not 0 <= age <= 120:
        raise ValueError(f"Invalid age: {age}")
    return age

for value in [25, -5, 150]:
    try:
        print("Age set to", set_age(value))
    except ValueError as error:
        print("Error:", error)

# Q5
try:
    open("no_such_file.txt")
except FileNotFoundError:
    print("File is missing.")
finally:
    print("Done")

# Q6
class ModelNotTrainedError(Exception):
    pass

class SimpleModel:
    def __init__(self):
        self.is_trained = False

    def train(self):
        self.is_trained = True

    def predict(self, x):
        if not self.is_trained:
            raise ModelNotTrainedError("Call train() before predict()")
        return x * 2

model = SimpleModel()
try:
    model.predict(5)
except ModelNotTrainedError as error:
    print("Error:", error)
model.train()
print("Prediction:", model.predict(5))

# Q7
def call_with_retry(func, retries=3):
    for attempt in range(1, retries + 1):
        try:
            return func()
        except Exception as error:
            logging.warning(f"Attempt {attempt} failed: {error}")
    raise RuntimeError(f"All {retries} attempts failed")

attempts = {"count": 0}
def flaky_api():
    attempts["count"] += 1
    if attempts["count"] < 3:
        raise ConnectionError("Server busy")
    return "Success!"

print(call_with_retry(flaky_api))
