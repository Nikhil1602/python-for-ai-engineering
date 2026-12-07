"""
Topic: Nested Data Structures
-----------------------------
What is it?   Lists and dictionaries inside each other.
Why need it?  Real data is rarely flat.
Real world:   API responses (JSON) are almost always nested dictionaries and lists.

Run me:  python 05_nested_structures.py
"""

# A list of dictionaries -> like rows in a table
students = [
    {"name": "Asha", "marks": [90, 85, 92]},
    {"name": "Ravi", "marks": [70, 75, 80]},
    {"name": "Meera", "marks": [88, 94, 91]},
]

# Access nested data step by step
print("Second student:", students[1]["name"])
print("Asha's first mark:", students[0]["marks"][0])

# Loop and calculate averages
for student in students:
    average = sum(student["marks"]) / len(student["marks"])
    print(f"{student['name']}: average {average:.1f}")

# A dictionary that looks like an API response
api_response = {
    "status": "success",
    "data": {
        "model": "text-classifier",
        "predictions": [
            {"label": "positive", "score": 0.91},
            {"label": "negative", "score": 0.09},
        ],
    },
}

top_prediction = api_response["data"]["predictions"][0]
print("Top label:", top_prediction["label"], "with score", top_prediction["score"])

# A 2D list (matrix) -> list of lists
matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
print("Row 2, Column 3:", matrix[1][2])
for row in matrix:
    print(row)
