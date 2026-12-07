# Virtual Environments and pip

## What is it?
- **pip** is Python's tool for installing libraries (packages) such as `numpy` or `pandas`.
- A **virtual environment** ("venv") is a private, isolated box of libraries for ONE project.

## Why do we need it?
Project A might need `pandas 1.5` while Project B needs `pandas 2.2`.
If everything is installed globally they fight each other. A venv keeps every project separate and clean.

## How does it work? (step by step)

### 1. Create a virtual environment (do this once per project)
```bash
# Windows
python -m venv .venv

# macOS / Linux
python3 -m venv .venv
```
This creates a folder called `.venv` inside your project.

### 2. Activate it (do this every time you open a new terminal)
```bash
# Windows (Command Prompt)
.venv\Scripts\activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```
You'll see `(.venv)` at the start of your terminal line. That means it's active.

> PowerShell error "running scripts is disabled"? Run this once:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### 3. Install packages with pip
```bash
pip install numpy               # install one package
pip install pandas matplotlib   # install several
pip install numpy==1.26.4       # install a specific version
pip list                        # see what's installed
pip uninstall numpy             # remove a package
```

### 4. Save and share your packages with requirements.txt
```bash
pip freeze > requirements.txt     # save the exact list
pip install -r requirements.txt   # install everything from the list
```
This repository already has a `requirements.txt` in the root folder.

### 5. Deactivate when you're done
```bash
deactivate
```

## Practice time
1. Create a new folder `venv_practice`, make a venv inside it and activate it.
2. Install the `requests` package and run `pip list`.
3. Create a `requirements.txt` with `pip freeze`. Open it and look inside.
4. Deactivate the venv.

## Real-world usage
Every professional Python/AI project uses a virtual environment plus a
`requirements.txt` (or `pyproject.toml`). When you clone a project from GitHub,
the first steps are almost always: create venv → activate → `pip install -r requirements.txt`.

> Tip: never upload the `.venv` folder to GitHub. It's listed in `.gitignore`.
