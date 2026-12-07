# JSON & APIs

Talk to web services - the way you'll use LLMs and other AI models.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 10_json_and_apis
python 02_get_request.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`02_get_request.py`](02_get_request.py) | Making a GET Request |
| 2 | [`03_post_request.py`](03_post_request.py) | Making a POST Request |
| 3 | [`04_api_keys_and_env_variables.py`](04_api_keys_and_env_variables.py) | Keeping API Keys Safe (environment variables) |
| 4 | [`05_mini_api_client.py`](05_mini_api_client.py) | Putting It Together - A Small, Reusable API Client |
| 📖 | [`01_what_is_an_api.md`](01_what_is_an_api.md) | What Is An Api (reading) |

---

### 1. Making a GET Request

1. **What is it?** Asking an API to GIVE you data.
2. **Why do we need it?** To fetch data from the internet into your Python program.
3. **How does it work?**
   ```python
   response = requests.get(url, timeout=10)
   data = response.json()
   ```
4. **Code example:** run [`02_get_request.py`](02_get_request.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/10_json_and_apis/`](../assignments/10_json_and_apis/).
6. **Real-world usage:** Getting data for a dataset, checking a model server's health.

---

### 2. Making a POST Request

1. **What is it?** Sending data TO an API (for example, a prompt or a new record).
2. **Why do we need it?** Most AI APIs work this way: you POST your input, it returns a prediction.
3. **How does it work?**
   ```python
   requests.post(url, json={"prompt": "Hi"}, timeout=10)
   ```
4. **Code example:** run [`03_post_request.py`](03_post_request.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/10_json_and_apis/`](../assignments/10_json_and_apis/).
6. **Real-world usage:** Sending a prompt to an LLM API, or an image to a vision model.

---

### 3. Keeping API Keys Safe (environment variables)

1. **What is it?** An environment variable is a setting stored OUTSIDE your code.
2. **Why do we need it?** NEVER write secret API keys directly in your code - if you push it to GitHub, anyone can steal and use your key.
3. **How does it work?**
   ```python
   api_key = os.getenv("MY_API_KEY")
   ```
4. **Code example:** run [`04_api_keys_and_env_variables.py`](04_api_keys_and_env_variables.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/10_json_and_apis/`](../assignments/10_json_and_apis/).
6. **Real-world usage:** Every LLM API (Anthropic, OpenAI, ...) reads its key from an env variable.

---

### 4. Putting It Together - A Small, Reusable API Client

1. **What is it?** A function/class that wraps API calls with error handling.
2. **Why do we need it?** Real projects call the same API many times - wrap it once, reuse it.
3. **How does it work?**
   ```python
   client = TodoClient()
   client.get_todos(user_id=1)
   ```
4. **Code example:** run [`05_mini_api_client.py`](05_mini_api_client.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/10_json_and_apis/`](../assignments/10_json_and_apis/).
6. **Real-world usage:** This is the same pattern used to call LLM APIs: build a payload -> POST it -> check errors -> read the JSON answer.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/10_json_and_apis/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
