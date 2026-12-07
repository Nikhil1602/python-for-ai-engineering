# Assignments: JSON & APIs
Lessons: `10_json_and_apis/`  ·  Needs: `pip install requests` and internet.

## 🟢 Easy
1. **JSON round trip** – Convert a dict to a JSON string with `json.dumps` (indent=2), print it, then convert it back with `json.loads`.
2. **Nested JSON** – From this JSON string, print the city and the second skill:
   `'{"user": {"name": "Asha", "address": {"city": "Pune"}, "skills": ["Python", "ML"]}}'`

## 🟡 Medium
3. **GET request** – Fetch `https://jsonplaceholder.typicode.com/todos` and print how many todos are completed.
4. **Query params** – Fetch comments for post 1 (`/comments?postId=1`) and print each commenter's email.

## 🔴 Challenging
5. **API → CSV** – Fetch all users from `/users` and save `name, email, city, company` to `users.csv`.
6. **Robust client** – Write `fetch_json(url)` with a timeout, `raise_for_status()`, and `try/except` that returns `None` on any error. Test it with a good URL and a broken one.

### 🤖 AI connection
Turning API data into a CSV (Q5) is a common first step in building your own dataset.
