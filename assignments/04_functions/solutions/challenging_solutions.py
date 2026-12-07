"""Solutions: Functions - Challenging (Q9-Q11)"""

# Q9
def digit_sum(n):
    if n < 10:                       # base case: a single digit
        return n
    return n % 10 + digit_sum(n // 10)

print("digit_sum(1234) =", digit_sum(1234))

# Q10
def evaluate(y_true, y_pred):
    correct = tp = fp = fn = 0
    for actual, predicted in zip(y_true, y_pred):
        if actual == predicted:
            correct += 1
        if actual == 1 and predicted == 1:
            tp += 1
        elif actual == 0 and predicted == 1:
            fp += 1
        elif actual == 1 and predicted == 0:
            fn += 1
    return {"accuracy": correct / len(y_true), "tp": tp, "fp": fp, "fn": fn}

print(evaluate([1, 0, 1, 1, 0, 1], [1, 0, 0, 1, 1, 1]))

# Q11
def apply_to_all(values, func):
    return [func(v) for v in values]

def double(x):
    return x * 2

numbers = [-3, 1, -2, 4]
print(apply_to_all(numbers, double))
print(apply_to_all(numbers, lambda x: x ** 2))
print(apply_to_all(numbers, abs))
