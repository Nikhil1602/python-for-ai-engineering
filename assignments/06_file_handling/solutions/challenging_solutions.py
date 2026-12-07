"""Solutions: File Handling - Challenging (Q6-Q7)"""

import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).parent / "output_files"
OUT.mkdir(exist_ok=True)
EXPERIMENTS_FILE = OUT / "experiments.json"


# Q6
def log_experiment(name, params, accuracy):
    # Load existing experiments (or start with an empty list)
    if EXPERIMENTS_FILE.exists():
        with open(EXPERIMENTS_FILE, encoding="utf-8") as f:
            experiments = json.load(f)
    else:
        experiments = []

    experiments.append({"name": name, "params": params, "accuracy": accuracy})

    with open(EXPERIMENTS_FILE, "w", encoding="utf-8") as f:
        json.dump(experiments, f, indent=2)


EXPERIMENTS_FILE.unlink(missing_ok=True)      # start fresh each time we run this demo
log_experiment("baseline", {"lr": 0.1}, 0.81)
log_experiment("lower_lr", {"lr": 0.01}, 0.88)
log_experiment("more_epochs", {"lr": 0.01, "epochs": 20}, 0.86)

with open(EXPERIMENTS_FILE, encoding="utf-8") as f:
    all_experiments = json.load(f)
best = max(all_experiments, key=lambda e: e["accuracy"])
print("Best experiment:", best)

# Q7 - scan the whole repository folder
repo_root = Path(__file__).resolve().parents[3]
extension_counts = Counter(p.suffix or "(no extension)" for p in repo_root.rglob("*") if p.is_file())
for extension, count in extension_counts.most_common():
    print(f"{extension}: {count}")
