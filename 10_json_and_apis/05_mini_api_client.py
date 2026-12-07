"""
Topic: Putting It Together - A Small, Reusable API Client
---------------------------------------------------------
What is it?   A function/class that wraps API calls with error handling.
Why need it?  Real projects call the same API many times - wrap it once, reuse it.
Real world:   This is the same pattern used to call LLM APIs:
              build a payload -> POST it -> check errors -> read the JSON answer.

Needs:   pip install requests
Run me:  python 05_mini_api_client.py
"""

import json
import requests


class TodoClient:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self, timeout=10):
        self.timeout = timeout

    def _get(self, path, params=None):
        response = requests.get(f"{self.BASE_URL}{path}", params=params, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def get_todos(self, user_id):
        return self._get("/todos", params={"userId": user_id})

    def completion_rate(self, user_id):
        todos = self.get_todos(user_id)
        done = sum(1 for todo in todos if todo["completed"])
        return done / len(todos)


def main():
    client = TodoClient()
    try:
        todos = client.get_todos(user_id=1)
        print(f"User 1 has {len(todos)} todos")
        print("First todo:", json.dumps(todos[0], indent=2))
        print(f"Completion rate: {client.completion_rate(1):.0%}")
    except requests.exceptions.RequestException as error:
        print("Could not reach the API:", error)


# What calling an LLM API usually looks like (pseudo-code, not run):
#
#   payload = {"model": "some-model", "messages": [{"role": "user", "content": "Hi!"}]}
#   headers = {"x-api-key": os.getenv("API_KEY")}
#   response = requests.post(API_URL, json=payload, headers=headers, timeout=30)
#   answer = response.json()
#
# In practice you'll use the provider's official Python SDK, which does this for you.

if __name__ == "__main__":
    main()
