"""
Topic: Making a POST Request
----------------------------
What is it?   Sending data TO an API (for example, a prompt or a new record).
Why need it?  Most AI APIs work this way: you POST your input, it returns a prediction.
Real world:   Sending a prompt to an LLM API, or an image to a vision model.

Needs:   pip install requests
Run me:  python 03_post_request.py
"""

import requests

url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "Learning APIs",
    "body": "POST requests send data to a server.",
    "userId": 1,
}

try:
    # json= converts the dict to JSON and sets the right header for you
    response = requests.post(url, json=new_post, timeout=10)
    response.raise_for_status()

    print("Status code:", response.status_code)   # 201 = Created
    created = response.json()
    print("Server replied with:", created)
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
