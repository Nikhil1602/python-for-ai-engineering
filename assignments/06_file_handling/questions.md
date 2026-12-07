# Assignments: File Handling
Lessons: `06_file_handling/`

## 🟢 Easy
1. **Diary** – Write 3 lines to `diary.txt`, then read the file and print it.
2. **Append** – Add a 4th line to `diary.txt` without deleting the others. Print the number of lines.
3. **JSON save/load** – Save a dictionary of your profile to `profile.json` and load it back.

## 🟡 Medium
4. **Word counter** – Read a text file and print: number of lines, words and characters, plus the 5 most common words.
5. **CSV writer** – Write a CSV of 5 products (`name, price, quantity`), then read it back and print the total stock value (`price × quantity`).

## 🔴 Challenging
6. **Experiment logger** – Write a function `log_experiment(name, params, accuracy)` that APPENDS one experiment to `experiments.json` (a list). Run it 3 times with different values, then load the file and print the best experiment.
7. **Folder report** – Using `pathlib`, scan a folder and print how many files there are of each extension (e.g. `.py: 12, .md: 3`).

### 🤖 AI connection
Q6 is a mini version of experiment-tracking tools like MLflow or Weights & Biases.
