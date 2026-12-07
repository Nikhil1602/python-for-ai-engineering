# Project 2: To-Do List App 🟡

## The task
A command-line to-do list that **remembers your tasks** between runs by saving them to a JSON file.

## Requirements
Show a menu in a loop:
```
1. Show tasks
2. Add task
3. Mark task as done
4. Delete task
5. Quit
```
- Each task is a dictionary: `{"title": "Learn pandas", "done": False}`.
- Show tasks with numbers and a ✔ for done ones: `1. [✔] Learn numpy`
- Save to `tasks.json` after every change; load it when the program starts.
- Handle wrong input (e.g. a task number that doesn't exist) without crashing.
- Put each action in its own function.

## Bonus ⭐
- Add a priority (high/medium/low) and sort by it.
- Show "3 of 5 tasks done".

## Concepts practised
lists · dictionaries · functions · `while` loop menu · `json` · `pathlib` · `try/except`
