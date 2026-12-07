"""
Topic: Type Hints
-----------------
What is it?   Optional labels that say what TYPE a variable or function expects.
Why need it?  Makes code easier to read and helps editors catch mistakes.
              Python does NOT enforce them at runtime - they are hints.
Real world:   Modern AI libraries (FastAPI, Pydantic, LangChain) use type hints everywhere.

Run me:  python 08_type_hints.py
"""

# Variable hints
name: str = "Asha"
age: int = 22
score: float = 91.5
is_active: bool = True


# Function hints: parameter types and the return type after ->
def greet(person: str) -> str:
    return f"Hello, {person}"


def average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)


def get_config() -> dict[str, int]:
    return {"epochs": 10, "batch_size": 32}


# A value that can be "str or None"
def find_user(user_id: int) -> str | None:
    users = {1: "Asha", 2: "Ravi"}
    return users.get(user_id)


print(greet(name))
print(average([1.0, 2.0, 3.0]))
print(get_config())
print(find_user(1), find_user(99))
