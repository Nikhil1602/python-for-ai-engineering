"""
Topic: Reading and Writing Text Files
-------------------------------------
What is it?   Saving data to a file and loading it back.
Why need it?  Data in variables disappears when the program ends. Files keep it.
Real world:   Saving training logs, reading text datasets, writing results.

File modes:
    "r"  read (default)       - file must exist
    "w"  write                - creates the file, or ERASES it if it exists
    "a"  append               - adds to the end
Run me:  python 01_read_write_text_files.py
"""

from pathlib import Path

# Save files next to this script, in a "sample_files" folder
folder = Path(__file__).parent / "sample_files"
folder.mkdir(exist_ok=True)                  # create the folder if needed
notes_file = folder / "notes.txt"

# 1) WRITE to a file. "with" closes the file automatically when done.
with open(notes_file, "w", encoding="utf-8") as file:
    file.write("Line 1: Python is great\n")     # \n = new line
    file.write("Line 2: AI is the future\n")
print("Written to", notes_file.name)

# 2) APPEND: add more lines without deleting old ones
with open(notes_file, "a", encoding="utf-8") as file:
    file.write("Line 3: Keep practising\n")

# 3) READ the whole file as one string
with open(notes_file, "r", encoding="utf-8") as file:
    content = file.read()
print("--- Whole file ---")
print(content)

# 4) READ line by line (best for big files)
print("--- Line by line ---")
with open(notes_file, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        print(line_number, line.strip())        # strip() removes the \n

# 5) READ all lines into a list
with open(notes_file, encoding="utf-8") as file:
    lines = file.readlines()
print("Number of lines:", len(lines))

# 6) Write a list of items, one per line
tasks = ["learn numpy", "learn pandas", "build a model"]
with open(folder / "tasks.txt", "w", encoding="utf-8") as file:
    for task in tasks:
        file.write(task + "\n")
print("Saved", len(tasks), "tasks.")

# Real-world example: a simple training log
with open(folder / "training_log.txt", "w", encoding="utf-8") as log:
    for epoch in range(1, 4):
        loss = round(1 / epoch, 3)
        log.write(f"epoch={epoch}, loss={loss}\n")
print("Log:\n" + (folder / "training_log.txt").read_text(encoding="utf-8"))
