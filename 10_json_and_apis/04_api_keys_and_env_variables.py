"""
Topic: Keeping API Keys Safe (environment variables)
----------------------------------------------------
What is it?   An environment variable is a setting stored OUTSIDE your code.
Why need it?  NEVER write secret API keys directly in your code - if you push it to
              GitHub, anyone can steal and use your key.
Real world:   Every LLM API (Anthropic, OpenAI, ...) reads its key from an env variable.

How to set an environment variable:
    Windows (PowerShell):   $env:MY_API_KEY = "abc123"
    Windows (cmd):          set MY_API_KEY=abc123
    macOS / Linux:          export MY_API_KEY=abc123

Popular option: put keys in a ".env" file and load it with
    pip install python-dotenv
and make sure ".env" is listed in .gitignore (it already is in this repo).

Run me:  python 04_api_keys_and_env_variables.py
"""

import os

# os.getenv returns None (or a default) if the variable is not set
api_key = os.getenv("MY_API_KEY")

if api_key is None:
    print("MY_API_KEY is not set. Set it in your terminal and run again.")
else:
    # Only show the first few characters - never print full secrets!
    print("Found API key starting with:", api_key[:4] + "****")

# Optional: load variables from a .env file
try:
    from dotenv import load_dotenv
    load_dotenv()           # reads a .env file in the current folder, if any
    print("python-dotenv is installed and .env (if present) was loaded.")
except ImportError:
    print("Tip: pip install python-dotenv to load keys from a .env file.")

# How it's used with a real API (example only):
# headers = {"Authorization": f"Bearer {api_key}"}
# requests.get(url, headers=headers)
