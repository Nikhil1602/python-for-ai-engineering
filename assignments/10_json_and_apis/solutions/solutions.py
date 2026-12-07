"""Solutions: JSON & APIs (Q1-Q6). Needs: pip install requests (+ internet for Q3-Q6)."""

import csv
import json
from pathlib import Path

import requests

BASE = "https://jsonplaceholder.typicode.com"

# Q1
profile = {"name": "Asha", "goal": "AI Engineer"}
text = json.dumps(profile, indent=2)
print(text)
print(json.loads(text)["goal"])

# Q2
raw = '{"user": {"name": "Asha", "address": {"city": "Pune"}, "skills": ["Python", "ML"]}}'
data = json.loads(raw)
print("City:", data["user"]["address"]["city"])
print("Second skill:", data["user"]["skills"][1])


# Q6 (defined first so the other answers can use it)
def fetch_json(url, params=None):
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch {url}: {error.__class__.__name__}")
        return None


# Q3
todos = fetch_json(f"{BASE}/todos")
if todos:
    completed = sum(1 for t in todos if t["completed"])
    print(f"{completed} of {len(todos)} todos are completed")

# Q4
comments = fetch_json(f"{BASE}/comments", params={"postId": 1})
if comments:
    for c in comments:
        print("Commenter:", c["email"])

# Q5
users = fetch_json(f"{BASE}/users")
if users:
    out_file = Path(__file__).parent / "users.csv"
    with open(out_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "email", "city", "company"])
        for u in users:
            writer.writerow([u["name"], u["email"], u["address"]["city"], u["company"]["name"]])
    print("Saved", len(users), "users to", out_file.name)

# Q6 test with a broken URL
print("Broken URL result:", fetch_json(f"{BASE}/this-does-not-exist"))
