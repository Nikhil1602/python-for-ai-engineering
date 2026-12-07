"""
Topic: Working with Paths and Folders (pathlib)
-----------------------------------------------
What is it?   pathlib.Path is the modern way to handle file and folder paths.
Why need it?  Windows paths use backslashes, Mac/Linux paths use forward slashes.
              pathlib handles that for you.
Real world:   Looping through a folder of images or CSV files to build a dataset.

Run me:  python 02_working_with_paths.py
"""

from pathlib import Path

here = Path(__file__).parent              # the folder this script is in
data_folder = here / "sample_files"       # use / to join paths (works on all OS)
data_folder.mkdir(exist_ok=True)

# Create a few files so we have something to look at
for name in ["a.txt", "b.txt", "data.csv"]:
    (data_folder / name).write_text(f"This is {name}\n", encoding="utf-8")

# Check if paths exist
print("Folder exists?", data_folder.exists())
print("Is it a folder?", data_folder.is_dir())

# Parts of a path
example = data_folder / "data.csv"
print("Name:     ", example.name)      # data.csv
print("Stem:     ", example.stem)      # data
print("Suffix:   ", example.suffix)    # .csv
print("Parent:   ", example.parent.name)

# List all files in a folder
print("\nAll files:")
for path in sorted(data_folder.iterdir()):
    print(" -", path.name)

# Find only certain files with glob patterns
print("\nOnly .txt files:")
for path in sorted(data_folder.glob("*.txt")):
    print(" -", path.name)

# Quick read/write helpers
quick = data_folder / "quick.txt"
quick.write_text("Saved in one line!", encoding="utf-8")
print("\nQuick read:", quick.read_text(encoding="utf-8"))
