"""
Project 2: To-Do List App - solution
Run:  python main.py
"""

import json
from pathlib import Path

TASKS_FILE = Path(__file__).parent / "tasks.json"


def load_tasks():
    if TASKS_FILE.exists():
        with open(TASKS_FILE, encoding="utf-8") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet. Add one!")
        return
    for number, task in enumerate(tasks, start=1):
        mark = "✔" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")
    done = sum(1 for t in tasks if t["done"])
    print(f"--- {done} of {len(tasks)} tasks done ---")


def add_task(tasks):
    title = input("Task title: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        print("Added!")
    else:
        print("Title can't be empty.")


def choose_task(tasks):
    """Ask for a task number and return its index, or None if invalid."""
    show_tasks(tasks)
    try:
        index = int(input("Task number: ")) - 1
        if 0 <= index < len(tasks):
            return index
    except ValueError:
        pass
    print("That's not a valid task number.")
    return None


def mark_done(tasks):
    index = choose_task(tasks)
    if index is not None:
        tasks[index]["done"] = True
        print("Nice work! ✔")


def delete_task(tasks):
    index = choose_task(tasks)
    if index is not None:
        removed = tasks.pop(index)
        print(f"Deleted: {removed['title']}")


def main():
    tasks = load_tasks()
    actions = {"1": show_tasks, "2": add_task, "3": mark_done, "4": delete_task}

    while True:
        print("\n1. Show tasks  2. Add task  3. Mark done  4. Delete  5. Quit")
        choice = input("Choose: ").strip()
        if choice == "5":
            print("Bye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Please choose 1-5.")
            continue
        action(tasks)
        save_tasks(tasks)


if __name__ == "__main__":
    main()
