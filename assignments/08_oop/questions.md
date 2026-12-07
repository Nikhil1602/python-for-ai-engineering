# Assignments: Object-Oriented Programming
Lessons: `08_oop/`

## 🟢 Easy
1. **Car class** – Create a `Car` class with `brand`, `model`, `year` and a method `description()`. Create 2 cars and print their descriptions.
2. **Counter class** – Create a `Counter` with methods `increment()`, `reset()` and an attribute `value`.
3. **`__str__`** – Add a `__str__` method to your `Car` so `print(car)` shows something nice.

## 🟡 Medium
4. **Bank account** – Create `BankAccount` with `deposit()`, `withdraw()` (no overdraft) and a `history` list of all transactions.
5. **Inheritance** – Create `Employee(name, salary)` with `annual_salary()`. Create `Manager(Employee)` with an extra `bonus`, and override `annual_salary()` to include it.
6. **Property** – Create a `Temperature` class storing Celsius, with a `fahrenheit` property, and a setter that refuses values below −273.15.

## 🔴 Challenging
7. **Shopping cart** – Create `Product` (dataclass: name, price) and `Cart` with `add(product, qty)`, `remove(name)`, `total()`, and `__len__` (number of items).
8. **Mini ML model API** – Create a base class `Model` with `fit(X, y)` and `predict(X)`. Implement:
   - `MeanRegressor` → always predicts the mean of `y` seen during `fit`
   - `MajorityClassifier` → always predicts the most common label from `fit`
   Use both with the same loop to show polymorphism.

### 🤖 AI connection
Q8 copies the scikit-learn design: every model has `fit()` and `predict()`.
