"""
Topic: CSV Files
----------------
What is it?   CSV = Comma-Separated Values. A simple table stored as text:
                  name,age,city
                  Asha,22,Pune
Why need it?  The most common format for datasets.
Real world:   Most beginner ML datasets (Kaggle etc.) are CSV files.
              Later you'll use pandas for this, but it's good to know the basics.

Run me:  python 03_csv_files.py
"""

import csv
from pathlib import Path

folder = Path(__file__).parent / "sample_files"
folder.mkdir(exist_ok=True)
csv_path = folder / "students.csv"

# 1) WRITE rows to a CSV
rows = [
    ["name", "age", "score"],     # header row
    ["Asha", 22, 91],
    ["Ravi", 24, 76],
    ["Meera", 21, 88],
]
with open(csv_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)
print("CSV saved.")

# 2) READ rows as lists
with open(csv_path, newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)                # every value is a STRING

# 3) READ rows as dictionaries (much easier to use!)
with open(csv_path, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    students = list(reader)

for student in students:
    print(f"{student['name']} scored {student['score']}")

# 4) Real-world example: average score (convert text -> number first)
scores = [int(s["score"]) for s in students]
print("Average score:", round(sum(scores) / len(scores), 2))

# 5) WRITE dictionaries
results = [{"model": "A", "accuracy": 0.91}, {"model": "B", "accuracy": 0.87}]
with open(folder / "results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["model", "accuracy"])
    writer.writeheader()
    writer.writerows(results)
print("Results saved to results.csv")
