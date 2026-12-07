"""
Topic: JSON Files
-----------------
What is it?   JSON = JavaScript Object Notation. Text that looks like Python dicts/lists.
Why need it?  The standard format for APIs, configs and saving structured data.
Real world:   Model configs, API responses from OpenAI/Hugging Face, saved results.

Python  <->  JSON
dict        object  {}
list        array   []
str         string
int/float   number
True/False  true/false
None        null

Run me:  python 04_json_files.py
"""

import json
from pathlib import Path

folder = Path(__file__).parent / "sample_files"
folder.mkdir(exist_ok=True)
config_path = folder / "config.json"

config = {
    "model_name": "sentiment-classifier",
    "epochs": 10,
    "learning_rate": 0.001,
    "use_gpu": False,
    "labels": ["positive", "negative"],
}

# 1) Save a dict to a JSON file  -> json.dump
with open(config_path, "w", encoding="utf-8") as file:
    json.dump(config, file, indent=4)         # indent makes it pretty
print("Config saved.")

# 2) Load a JSON file back into a dict  -> json.load
with open(config_path, encoding="utf-8") as file:
    loaded = json.load(file)
print("Loaded epochs:", loaded["epochs"])
print("Labels:", loaded["labels"])

# 3) Convert to/from a JSON STRING (no file)  -> json.dumps / json.loads
json_text = json.dumps({"name": "Asha", "skills": ["Python"]})
print("As JSON text:", json_text, type(json_text))

back_to_dict = json.loads(json_text)
print("Back to dict:", back_to_dict["skills"], type(back_to_dict))

# Real-world example: an API-like response stored as text
response_text = '{"status": "ok", "prediction": {"label": "positive", "score": 0.93}}'
response = json.loads(response_text)
print("Prediction:", response["prediction"]["label"])
