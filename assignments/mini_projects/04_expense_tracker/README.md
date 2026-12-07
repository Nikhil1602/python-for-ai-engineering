# Project 4: Expense Tracker 🔴

## The task
Build a personal expense tracker that stores expenses in a CSV file and creates a monthly report with a chart.

## Requirements
1. An `Expense` **dataclass**: `date` (YYYY-MM-DD), `category`, `description`, `amount`.
2. An `ExpenseTracker` **class** with methods:
   - `add(expense)` – validates (amount > 0, date format correct) and raises `ValueError` if bad
   - `save()` / `load()` – to and from `expenses.csv`
   - `total()` and `total_by_category()`
   - `report()` – uses **pandas** to show spending per category and per month
   - `plot()` – uses **matplotlib** to draw a bar chart of spending per category and saves it as a PNG
3. A simple menu: add expense / show report / show chart / quit.
4. Invalid input must never crash the program.

## Bonus ⭐
- Set a monthly budget and warn when you go over it.
- Find the category with the biggest increase compared to last month.

## Concepts practised
OOP · dataclasses · CSV · `datetime` · error handling · pandas groupby · matplotlib
