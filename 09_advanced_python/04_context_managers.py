"""
Topic: Context Managers (the "with" statement)
----------------------------------------------
What is it?   Something that sets up a resource and ALWAYS cleans it up afterwards.
Why need it?  Prevents forgetting to close files, connections, etc. - even if an error happens.
Real world:   with open(...) as f:     with torch.no_grad():     with db.connect() as conn:

Run me:  python 04_context_managers.py
"""

import time
from contextlib import contextmanager

# You've already used one: open()
# with open("file.txt") as f:   -> file is closed automatically at the end


# Make your own with @contextmanager
@contextmanager
def timer(task_name):
    start = time.time()
    print(f"Starting: {task_name}")
    yield                           # the code inside the "with" block runs here
    print(f"Finished: {task_name} in {time.time() - start:.3f}s")


with timer("data loading"):
    total = sum(range(500_000))


# Class-based version (uses __enter__ and __exit__)
class DatabaseConnection:
    def __enter__(self):
        print("Connecting to database...")
        return self

    def query(self, sql):
        return f"Result of: {sql}"

    def __exit__(self, error_type, error, traceback):
        print("Closing connection (always happens).")


with DatabaseConnection() as db:
    print(db.query("SELECT * FROM users"))
