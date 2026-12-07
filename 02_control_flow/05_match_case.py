"""
Topic: match / case  (Python 3.10+)
-----------------------------------
What is it?   A clean way to compare one value against many options.
Why need it?  Easier to read than a long chain of if/elif.
Real world:   Choosing which model or command to run based on a user's choice.

Run me:  python 05_match_case.py
"""

def describe_command(command):
    match command:
        case "start":
            return "Starting the program..."
        case "stop":
            return "Stopping the program..."
        case "help" | "?":            # | means "or"
            return "Available commands: start, stop, help"
        case _:                       # _ means "anything else"
            return f"Unknown command: {command}"


for cmd in ["start", "?", "dance"]:
    print(cmd, "->", describe_command(cmd))


def choose_model(task):
    match task:
        case "text":
            return "Use a language model"
        case "image":
            return "Use a vision model"
        case _:
            return "Use a general model"


print(choose_model("image"))
