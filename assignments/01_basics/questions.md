# Assignments: Python Basics
Lessons: `01_python_basics/`  ·  Write your answers in a new file, e.g. `my_easy.py`.
Only open `solutions/` **after** you've tried!

## 🟢 Easy
1. **About me** – Create variables for your name, age, city and favourite language. Print one sentence using an f-string.
2. **Type detective** – Create one variable of each type: `str`, `int`, `float`, `bool`, `None`. Print each value and its `type()`.
3. **Rectangle** – Given `length = 12` and `width = 5`, print the area and the perimeter.
4. **Shout and whisper** – Given `text = "  Hello Python  "`, print it stripped, in UPPER case and in lower case.

## 🟡 Medium
5. **Temperature converter** – Convert `celsius = 37.5` to Fahrenheit (`F = C × 9/5 + 32`). Print with 1 decimal place.
6. **Initials** – Given `full_name = "ada lovelace byron"`, print the initials in capitals: `A.L.B.`
7. **Simple interest** – Given principal `10000`, rate `7.5` (%), time `3` years, print the interest and the final amount. (`SI = P × R × T / 100`)
8. **String surgery** – Given `email = "student.name@example.com"`, print the username (before `@`) and the domain (after `@`).

## 🔴 Challenging
9. **Receipt printer** – Given three items with prices and quantities, print a neat receipt with aligned columns, a subtotal, 18% tax and the total. Example:
   ```
   Item        Qty    Price
   Notebook      2    50.00
   Pen           5    10.00
   Bag           1   799.00
   ------------------------
   Subtotal:         949.00
   Tax (18%):        170.82
   Total:           1119.82
   ```
10. **Seconds converter** – Given `total_seconds = 98765`, print it as `1 day(s), 3 hour(s), 26 minute(s), 5 second(s)`. *(Hint: use `//` and `%`.)*

### 🤖 AI connection
In Q9 you formatted text output — the same skill you'll use to build prompts for LLMs with f-strings.
