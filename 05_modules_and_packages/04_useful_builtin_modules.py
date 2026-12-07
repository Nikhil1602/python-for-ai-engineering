"""
Topic: Useful Built-in Modules (the "standard library")
-------------------------------------------------------
What is it?   Modules that come with Python - no installation needed.
Why need it?  They solve everyday problems: dates, randomness, files, counting.
Real world:   random.seed() for reproducible ML experiments,
              pathlib for dataset paths, collections.Counter for word counts.

Run me:  python 04_useful_builtin_modules.py
"""

# random: random numbers and choices
import random
random.seed(42)                    # same "random" results every run (reproducible!)
print("Random int:", random.randint(1, 100))
print("Random choice:", random.choice(["cat", "dog", "bird"]))
data = [1, 2, 3, 4, 5]
random.shuffle(data)               # shuffle data before training
print("Shuffled:", data)

# datetime: dates and times
from datetime import datetime, timedelta
now = datetime.now()
print("Now:", now.strftime("%Y-%m-%d %H:%M"))
print("One week later:", (now + timedelta(days=7)).strftime("%Y-%m-%d"))

# os and pathlib: work with files and folders
import os
from pathlib import Path
print("Current folder:", os.getcwd())
this_file = Path(__file__)
print("This file's name:", this_file.name)
print("Its folder:", this_file.parent.name)

# collections: smarter containers
from collections import Counter, defaultdict
words = "ai ml ai data ai ml".split()
print("Word counts:", Counter(words))
print("Most common:", Counter(words).most_common(1))

groups = defaultdict(list)          # missing keys start as an empty list
for name, team in [("Asha", "AI"), ("Ravi", "Web"), ("Meera", "AI")]:
    groups[team].append(name)
print("Teams:", dict(groups))

# time: measure how long something takes
import time
start = time.time()
total = sum(range(1_000_000))
print(f"Summed a million numbers in {time.time() - start:.4f} seconds")

# statistics: quick stats
import statistics
scores = [70, 85, 90, 95, 60]
print("Mean:", statistics.mean(scores), "| Median:", statistics.median(scores))
