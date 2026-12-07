"""
Project 4: Expense Tracker - solution
Run:  python main.py
      python main.py --demo     (adds sample data and shows the report + chart)
"""

import csv
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
DATA_FILE = HERE / "expenses.csv"
MONTHLY_BUDGET = 20000


@dataclass
class Expense:
    date: str
    category: str
    description: str
    amount: float


class ExpenseTracker:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = Path(data_file)
        self.expenses = []

    # ---------- adding & validating ----------
    def add(self, expense):
        datetime.strptime(expense.date, "%Y-%m-%d")      # raises ValueError if the format is wrong
        if expense.amount <= 0:
            raise ValueError("Amount must be greater than 0")
        expense.category = expense.category.strip().title()
        self.expenses.append(expense)

    # ---------- saving & loading ----------
    def save(self):
        with open(self.data_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["date", "category", "description", "amount"])
            writer.writeheader()
            writer.writerows(asdict(e) for e in self.expenses)

    def load(self):
        self.expenses = []
        if not self.data_file.exists():
            return
        with open(self.data_file, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                self.expenses.append(Expense(row["date"], row["category"],
                                             row["description"], float(row["amount"])))

    # ---------- analysis ----------
    def to_dataframe(self):
        df = pd.DataFrame([asdict(e) for e in self.expenses])
        if not df.empty:
            df["date"] = pd.to_datetime(df["date"])
            df["month"] = df["date"].dt.to_period("M").astype(str)
        return df

    def total(self):
        return sum(e.amount for e in self.expenses)

    def total_by_category(self):
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def report(self):
        df = self.to_dataframe()
        if df.empty:
            print("No expenses yet.")
            return
        print(f"\nTotal spent: {self.total():,.2f}")
        print("\nBy category:")
        print(df.groupby("category")["amount"].sum().sort_values(ascending=False).to_string())
        monthly = df.groupby("month")["amount"].sum()
        print("\nBy month:")
        print(monthly.to_string())
        for month, spent in monthly.items():
            if spent > MONTHLY_BUDGET:
                print(f"⚠️  Over budget in {month}: {spent:,.0f} > {MONTHLY_BUDGET:,}")

    def plot(self):
        totals = self.total_by_category()
        if not totals:
            print("Nothing to plot.")
            return
        plt.figure(figsize=(7, 4))
        plt.bar(list(totals.keys()), list(totals.values()), color="teal")
        plt.title("Spending by Category")
        plt.ylabel("Amount")
        plt.tight_layout()
        chart = HERE / "spending_chart.png"
        plt.savefig(chart)
        print(f"Chart saved to {chart.name}")
        plt.show()


def ask_expense():
    date = input("Date (YYYY-MM-DD, empty = today): ").strip() or datetime.now().strftime("%Y-%m-%d")
    category = input("Category (Food, Travel, ...): ")
    description = input("Description: ")
    amount = float(input("Amount: "))            # may raise ValueError -> handled by caller
    return Expense(date, category, description, amount)


def add_demo_data(tracker):
    samples = [
        ("2026-11-02", "Food", "Groceries", 3200), ("2026-11-05", "Travel", "Metro card", 1500),
        ("2026-11-12", "Learning", "Python course", 4999), ("2026-11-20", "Food", "Restaurant", 1800),
        ("2026-12-01", "Rent", "December rent", 15000), ("2026-12-03", "Food", "Groceries", 2900),
        ("2026-12-05", "Learning", "AI book", 899), ("2026-12-06", "Travel", "Cab", 650),
    ]
    for date, cat, desc, amount in samples:
        tracker.add(Expense(date, cat, desc, amount))


def main():
    tracker = ExpenseTracker()
    tracker.load()

    if "--demo" in sys.argv:
        tracker.expenses = []
        add_demo_data(tracker)
        tracker.save()
        tracker.report()
        tracker.plot()
        return

    while True:
        choice = input("\n1. Add expense  2. Report  3. Chart  4. Quit\nChoose: ").strip()
        if choice == "1":
            try:
                tracker.add(ask_expense())
                tracker.save()
                print("Saved!")
            except ValueError as error:
                print("Invalid input:", error)
        elif choice == "2":
            tracker.report()
        elif choice == "3":
            tracker.plot()
        elif choice == "4":
            break
        else:
            print("Please choose 1-4.")


if __name__ == "__main__":
    main()
