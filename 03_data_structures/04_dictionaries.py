"""
Topic: Dictionaries
-------------------
What is it?   A collection of KEY: VALUE pairs:  {"name": "Asha", "age": 22}
Why need it?  To look up values by a meaningful name instead of a number position.
Real world:   JSON from APIs, model settings (config), word counts.

Run me:  python 04_dictionaries.py
"""

student = {
    "name": "Asha",
    "age": 22,
    "skills": ["Python", "SQL"],
}

# Get values by key
print("Name:", student["name"])
print("Skills:", student["skills"])

# .get() is safer: returns None (or a default) if the key is missing
print("City:", student.get("city"))
print("City:", student.get("city", "Unknown"))

# Add or change values
student["city"] = "Pune"      # new key
student["age"] = 23           # change existing key
print("Updated:", student)

# Remove
del student["city"]
removed_age = student.pop("age")
print("Removed age:", removed_age, "| Now:", student)

# Loop through a dictionary
config = {"learning_rate": 0.001, "epochs": 10, "batch_size": 32}
for key in config:
    print("Key:", key)
for value in config.values():
    print("Value:", value)
for key, value in config.items():
    print(f"{key} = {value}")

# Check if a key exists
print("Has 'epochs'?", "epochs" in config)
print("Number of keys:", len(config))

# Merge two dictionaries
defaults = {"epochs": 10, "optimizer": "adam"}
user_settings = {"epochs": 50}
final = defaults | user_settings     # right side wins (Python 3.9+)
print("Merged config:", final)

# Real-world example: count words
text = "ai is fun and ai is powerful"
word_counts = {}
for word in text.split():
    word_counts[word] = word_counts.get(word, 0) + 1
print("Word counts:", word_counts)
