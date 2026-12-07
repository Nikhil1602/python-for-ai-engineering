# Assignments: Functions
Lessons: `04_functions/`

## 🟢 Easy
1. **Greeter** – Write `greet(name, greeting="Hello")` that returns e.g. `"Hello, Asha!"`. Call it with and without the second argument.
2. **Max of three** – Write `max_of_three(a, b, c)` without using the built-in `max()`.
3. **Is palindrome?** – Write `is_palindrome(word)` that returns `True` for words like `"Level"` (ignore case).
4. **Lambda sort** – Sort `[("pen", 10), ("bag", 799), ("book", 250)]` by price using `sorted()` and a `lambda`.

## 🟡 Medium
5. **Stats function** – Write `describe(numbers)` that returns a dictionary with `count`, `mean`, `min`, `max`.
6. **Flexible average** – Write `average(*numbers)` that works with any number of arguments and returns `0` when called with none.
7. **Text cleaner** – Write `clean(text, remove_digits=False)` that lowercases, strips, removes punctuation (`.,!?`) and optionally removes digits.
8. **map & filter** – Given a list of prices, use `map` to add 18% tax, then `filter` to keep only prices above 500.

## 🔴 Challenging
9. **Recursive sum of digits** – Write `digit_sum(n)` recursively: `digit_sum(1234)` → `10`.
10. **Accuracy & friends** – Write `evaluate(y_true, y_pred)` that returns accuracy, and the number of true positives, false positives and false negatives (labels are 0/1).
11. **Function as argument** – Write `apply_to_all(values, func)` that returns a new list. Use it with three different functions: a normal function, a lambda and a built-in (like `abs`).

### 🤖 AI connection
Q10 calculates real ML evaluation metrics, by hand. Later scikit-learn will do it for you.
