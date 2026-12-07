"""Solutions: File Handling - Easy & Medium (Q1-Q5)"""

import csv
import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).parent / "output_files"
OUT.mkdir(exist_ok=True)

# Q1
diary = OUT / "diary.txt"
with open(diary, "w", encoding="utf-8") as f:
    f.write("Day 1: Learned variables\n")
    f.write("Day 2: Learned loops\n")
    f.write("Day 3: Learned functions\n")
print(diary.read_text(encoding="utf-8"))

# Q2
with open(diary, "a", encoding="utf-8") as f:
    f.write("Day 4: Learned files\n")
with open(diary, encoding="utf-8") as f:
    print("Lines:", len(f.readlines()))

# Q3
profile = {"name": "Asha", "goal": "AI Engineer", "skills": ["Python", "Pandas"]}
with open(OUT / "profile.json", "w", encoding="utf-8") as f:
    json.dump(profile, f, indent=2)
with open(OUT / "profile.json", encoding="utf-8") as f:
    print("Loaded profile:", json.load(f))

# Q4 (we use the diary file as our text)
text = diary.read_text(encoding="utf-8")
words = text.lower().split()
print("Lines:", len(text.splitlines()), "| Words:", len(words), "| Characters:", len(text))
print("Most common words:", Counter(words).most_common(5))

# Q5
products = [
    ["name", "price", "quantity"],
    ["Laptop", 55000, 3], ["Mouse", 500, 20], ["Keyboard", 1500, 10],
    ["Monitor", 12000, 5], ["Webcam", 2500, 8],
]
with open(OUT / "products.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(products)

total_value = 0
with open(OUT / "products.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        total_value += float(row["price"]) * int(row["quantity"])
print(f"Total stock value: {total_value:,.2f}")
