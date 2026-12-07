"""Solutions: Data Structures - Medium (Q5-Q8)"""

# Q5. Word frequency
text = "the quick brown fox jumps over the lazy dog the end"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
top_three = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:3]
print("Top 3 words:", top_three)
# (Shortcut: from collections import Counter; Counter(text.split()).most_common(3))

# Q6. Common friends
asha_friends = {"Ravi", "Meera", "John", "Sara"}
ravi_friends = {"Asha", "Meera", "Sara", "Kabir"}
print("Shared friends:", asha_friends & ravi_friends)
print("Only Asha's friends:", asha_friends - ravi_friends)

# Q7. Comprehensions
squares = [n ** 2 for n in range(1, 11)]
sentence = "Python makes machine learning simple and powerful"
long_words = [w for w in sentence.split() if len(w) > 4]
word_lengths = {w: len(w) for w in sentence.split()}
print(squares)
print(long_words)
print(word_lengths)

# Q8. Student report
students = [
    {"name": "Asha", "marks": [88, 92, 79]},
    {"name": "Ravi", "marks": [70, 65, 80]},
    {"name": "Meera", "marks": [95, 90, 98]},
]
best_name, best_average = None, -1
for student in students:
    average = sum(student["marks"]) / len(student["marks"])
    print(f"{student['name']}: {average:.1f}")
    if average > best_average:
        best_name, best_average = student["name"], average
print("Top student:", best_name)
