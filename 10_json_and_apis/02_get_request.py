"""
Topic: Making a GET Request
---------------------------
What is it?   Asking an API to GIVE you data.
Why need it?  To fetch data from the internet into your Python program.
Real world:   Getting data for a dataset, checking a model server's health.

Needs:   pip install requests      (and an internet connection)
Run me:  python 02_get_request.py

We use https://jsonplaceholder.typicode.com - a free, fake API for practice.
"""

import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    # timeout = give up after 10 seconds instead of waiting forever
    response = requests.get(url, timeout=10)

    print("Status code:", response.status_code)     # 200 means OK

    # raise_for_status() raises an error for 4xx/5xx status codes
    response.raise_for_status()

    # .json() converts the JSON text into a Python dictionary
    user = response.json()
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])

    # Query parameters: ?userId=1  -> pass them with params=
    posts = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params={"userId": 1},
        timeout=10,
    ).json()
    print(f"User 1 has {len(posts)} posts. First title: {posts[0]['title']!r}")

except requests.exceptions.RequestException as error:
    # Covers no internet, timeouts, bad status codes, ...
    print("Request failed:", error)
    print("Check your internet connection and try again.")
