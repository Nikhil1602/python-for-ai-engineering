# 🐍 Python for AI Engineering

A **beginner-friendly, self-paced Python course** that takes you from *"I've never written code"* to having the Python skills you need to start learning **AI, Machine Learning and LLM engineering**.

- 📂 **One concept per file.** Short, heavily commented `.py` files you can read top to bottom and run on their own.
- 🧭 **A guided path.** Every topic follows the same six steps (see below).
- 🏋️ **Practice built in.** Easy, Medium and Challenging assignments for every module, with solutions kept separate.
- 🤖 **AI-focused.** Examples use things like training loops, datasets, model configs and API calls, so you see why each topic matters.

---

## Table of contents
1. [Learning objectives](#learning-objectives)
2. [Prerequisites & installation](#prerequisites--installation)
3. [Repository structure](#repository-structure)
4. [How every topic is taught](#how-every-topic-is-taught)
5. [Learning roadmap](#learning-roadmap)
6. [How to run the Python files](#how-to-run-the-python-files)
7. [How to do the assignments](#how-to-do-the-assignments)
8. [Progress checklist](#progress-checklist)
9. [How to revise](#how-to-revise)
10. [Contributing & adding new exercises](#contributing--adding-new-exercises)

---

## Learning objectives

By the end of this repository you will be able to:

- Write clean Python using variables, data types, conditions, loops and functions
- Organise code into modules, packages and classes (OOP)
- Read and write text, CSV and JSON files, and handle errors well
- Use iterators, generators, decorators and context managers with confidence
- Call web APIs and keep API keys safe
- Explore and clean data with **NumPy** and **Pandas**
- Visualise data with **Matplotlib** and **Seaborn**
- Train, evaluate, save and reuse machine learning models with **scikit-learn**
- Build complete mini projects that combine everything

---

## Prerequisites & installation

**You need:** a computer, about 1 hour a day, and curiosity. No previous coding experience is required.

### 1. Install Python (3.10 or newer)
| OS | Steps |
|----|-------|
| **Windows** | Download from [python.org/downloads](https://www.python.org/downloads/). In the installer, **tick "Add python.exe to PATH"**, then click *Install Now*. |
| **macOS** | Download from [python.org/downloads](https://www.python.org/downloads/), or run `brew install python` if you use Homebrew. |
| **Linux** | Usually already installed. Otherwise: `sudo apt install python3 python3-venv python3-pip` |

Check it worked (open a new terminal):
```bash
python --version        # Windows
python3 --version       # macOS / Linux
```

### 2. Install a code editor
[**VS Code**](https://code.visualstudio.com/) is recommended. Install the **Python** and **Jupyter** extensions from the Extensions tab.

### 3. Get this repository
```bash
git clone https://github.com/<your-username>/python-for-ai-engineering.git
cd python-for-ai-engineering
```
(Or just download the folder as a ZIP.)

### 4. Create a virtual environment and install the libraries
You only need the libraries from **Module 10** onwards, but setting this up now is easiest.
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Then, on any OS:
pip install -r requirements.txt
```
New to virtual environments? Read [`05_modules_and_packages/05_virtual_env_and_pip.md`](05_modules_and_packages/05_virtual_env_and_pip.md).

---

## Repository structure

```text
python-for-ai-engineering/
│
├── README.md                     ← you are here (the central guide)
├── requirements.txt              ← all libraries:  pip install -r requirements.txt
├── datasets/                     ← small CSV datasets used by lessons & assignments
│
├── 01_python_basics/             ← print, variables, types, strings, numbers, operators, input
├── 02_control_flow/              ← if/elif/else, for, while, break/continue, match-case
├── 03_data_structures/           ← lists, tuples, sets, dicts, nesting, comprehensions
├── 04_functions/                 ← functions, arguments, return, scope, lambda, map/filter/zip, recursion, type hints
├── 05_modules_and_packages/      ← imports, your own modules & packages, standard library, venv & pip
├── 06_file_handling/             ← text files, paths, CSV, JSON
├── 07_error_handling/            ← try/except, raise, custom exceptions, logging
├── 08_oop/                       ← classes, objects, inheritance, encapsulation, polymorphism, magic methods, dataclasses
├── 09_advanced_python/           ← iterators, generators, decorators, context managers, *args/**kwargs
├── 10_json_and_apis/             ← what an API is, GET/POST requests, API keys, a reusable API client
├── 11_python_libraries/
│   ├── 01_numpy/                 ← arrays, vectorised maths, indexing & reshaping
│   ├── 02_pandas/                ← DataFrames, exploring, filtering, cleaning, grouping
│   ├── 03_matplotlib/            ← line, bar, scatter, histogram, subplots
│   ├── 04_seaborn/               ← statistical charts & heatmaps
│   ├── 05_jupyter_notebook/      ← how to use notebooks + a starter notebook
│   └── 06_scikit_learn/          ← first model, classification, train/test & evaluation
├── 12_ai_engineering_essentials/ ← datasets, preprocessing, pipelines, end-to-end ML project, next steps
│
└── assignments/
    ├── 01_basics/ … 10_json_and_apis/      ← questions.md + solutions/ for each module
    ├── 11_python_libraries/                ← numpy, pandas, visualization, scikit_learn
    └── mini_projects/                      ← 5 projects combining many concepts
```

Every lesson folder has its own **`README.md`** listing its topics in order, with a short explanation of each one.

---

## How every topic is taught

Each topic follows the same six steps, so you always know what comes next:

| Step | Where you'll find it |
|------|----------------------|
| **1. What is it?** — the idea in plain words | Top of every `.py` file and in the folder's `README.md` |
| **2. Why do we need it?** — the problem it solves | Top of every `.py` file and in the folder's `README.md` |
| **3. How does it work?** — a tiny example | The folder's `README.md` |
| **4. Code example** — runnable and fully commented | The `.py` file itself |
| **5. Practice time** — solve it yourself | `assignments/<module>/questions.md` |
| **6. Real-world usage** — where it's used in AI work | Top of every `.py` file, plus examples inside the code |

---

## Learning roadmap

Suggested pace: **1–1.5 hours per day**. Go faster or slower, it's your course.

| Phase | Module | Topics | Suggested time |
|-------|--------|--------|----------------|
| **🌱 Phase 1: Foundations** | [01 Python Basics](01_python_basics/) | print, variables, data types, comments, strings, numbers, type conversion, operators, input/output | Week 1 |
| | [02 Control Flow](02_control_flow/) | if/elif/else, for, while, break/continue/pass, match-case | Week 2 |
| | [03 Data Structures](03_data_structures/) | lists, tuples, sets, dictionaries, nested data, comprehensions | Week 2–3 |
| | [04 Functions](04_functions/) | def, parameters, return, scope, lambda, map/filter/zip, recursion, type hints | Week 3 |
| | 🛠️ Mini project 1 | [Number Guessing Game](assignments/mini_projects/01_number_guessing_game/) | |
| **🌿 Phase 2: Writing real programs** | [05 Modules & Packages](05_modules_and_packages/) | imports, own modules/packages, standard library, **virtual environments & pip** | Week 4 |
| | [06 File Handling](06_file_handling/) | text files, pathlib, CSV, JSON | Week 4 |
| | [07 Error Handling](07_error_handling/) | try/except/else/finally, raise, custom exceptions, logging | Week 5 |
| | 🛠️ Mini projects 2 & 3 | [To-Do List App](assignments/mini_projects/02_todo_list_app/), [Text Analyzer](assignments/mini_projects/03_text_analyzer/) | |
| **🌳 Phase 3: Intermediate Python** | [08 OOP](08_oop/) | classes, objects, attributes, methods, inheritance, encapsulation, polymorphism, magic methods, dataclasses | Week 5–6 |
| | [09 Advanced Python](09_advanced_python/) | iterators, generators, decorators, context managers, unpacking | Week 6–7 |
| | [10 JSON & APIs](10_json_and_apis/) | APIs, GET/POST with `requests`, API keys & env variables, API clients | Week 7 |
| **🤖 Phase 4: Python for AI** | [11.1 NumPy](11_python_libraries/01_numpy/) | arrays, vectorised maths, indexing, reshaping | Week 8 |
| | [11.2 Pandas](11_python_libraries/02_pandas/) | DataFrames, EDA, filtering, cleaning, grouping, merging | Week 8–9 |
| | [11.3 Matplotlib](11_python_libraries/03_matplotlib/) & [11.4 Seaborn](11_python_libraries/04_seaborn/) | line/bar/scatter/hist charts, heatmaps, box plots | Week 9 |
| | [11.5 Jupyter](11_python_libraries/05_jupyter_notebook/) | notebooks, cells, shortcuts | Week 9 |
| | 🛠️ Mini project 4 | [Expense Tracker](assignments/mini_projects/04_expense_tracker/) | |
| | [11.6 Scikit-learn](11_python_libraries/06_scikit_learn/) | regression, classification, train/test split, metrics, cross-validation | Week 10 |
| | [12 AI Engineering Essentials](12_ai_engineering_essentials/) | datasets, preprocessing, pipelines, saving models, end-to-end project | Week 11 |
| | 🛠️ Mini project 5 | [Student Result Predictor](assignments/mini_projects/05_student_result_predictor/) | Week 12 |
| **🚀 Next** | [What to learn next](12_ai_engineering_essentials/05_next_steps_for_ai_engineers.md) | PyTorch, LLM APIs, RAG, agents, FastAPI, MLOps | |

> **Recommended sequence:** follow the modules **in number order**. Each one builds on the previous ones.
> Inside a module, follow the **file numbers** (`01_…`, `02_…`). Do the module's assignments before moving on.

---

## How to run the Python files

1. **Open a terminal** in the repository folder (in VS Code: *Terminal → New Terminal*).
2. **Activate your virtual environment** (see [installation step 4](#4-create-a-virtual-environment-and-install-the-libraries)).
3. **Go into a module folder and run a file:**
   ```bash
   cd 01_python_basics
   python 01_hello_world.py          # Windows
   python3 01_hello_world.py         # macOS / Linux
   ```
4. **Read the file and its output side by side.** Every important line has a comment explaining it.
5. **Experiment!** Change a value, predict what will happen, run it again. This is the fastest way to learn.

**Good to know**
- In VS Code you can also press the ▶️ *Run Python File* button in the top-right corner.
- Files that need typing (like `10_input_output.py`) will wait for your input in the terminal.
- Chart files open a window. Close it to continue. Charts are also saved to a `plots/` folder.
- API files (`10_json_and_apis/`) need an internet connection.
- Files in `05_modules_and_packages/` import their neighbours, so run them from **inside** that folder.

---

## How to do the assignments

Every module has a matching folder in [`assignments/`](assignments/) with a `questions.md` and a separate `solutions/` folder.

| Level | What it means |
|-------|---------------|
| 🟢 Easy | One concept, straight from the lesson. Do all of them. |
| 🟡 Medium | Combines a few concepts. Do most of them. |
| 🔴 Challenging | A real-world-style problem. Try at least one. |

**The method:**
1. Finish the lesson files first.
2. Create your own file, e.g. `assignments/01_basics/my_answers.py`.
3. Give each question an honest **15–20 minutes** before peeking.
4. Run your code, then compare with `solutions/`. There's usually more than one right answer.
5. After every 2–3 modules, build the matching **mini project** (see the [roadmap](#learning-roadmap)).

More tips in [`assignments/README.md`](assignments/README.md).

---

## Progress checklist

Tick these off as you go (edit this file, or copy the list into your own notes).

**Phase 1: Foundations**
- [ ] 01 Python Basics: lessons + assignments
- [ ] 02 Control Flow: lessons + assignments
- [ ] 03 Data Structures: lessons + assignments
- [ ] 04 Functions: lessons + assignments
- [ ] 🛠️ Mini project 1: Number Guessing Game

**Phase 2: Writing real programs**
- [ ] 05 Modules, Packages & venv: lessons + assignments
- [ ] 06 File Handling: lessons + assignments
- [ ] 07 Error Handling: lessons + assignments
- [ ] 🛠️ Mini project 2: To-Do List App
- [ ] 🛠️ Mini project 3: Text Analyzer

**Phase 3: Intermediate Python**
- [ ] 08 OOP: lessons + assignments
- [ ] 09 Advanced Python: lessons + assignments
- [ ] 10 JSON & APIs: lessons + assignments

**Phase 4: Python for AI**
- [ ] 11.1 NumPy: lessons + assignments
- [ ] 11.2 Pandas: lessons + assignments
- [ ] 11.3–11.4 Matplotlib & Seaborn: lessons + assignments
- [ ] 11.5 Jupyter Notebook: starter notebook completed
- [ ] 🛠️ Mini project 4: Expense Tracker
- [ ] 11.6 Scikit-learn: lessons + assignments
- [ ] 12 AI Engineering Essentials: all lessons
- [ ] 🛠️ Mini project 5: Student Result Predictor
- [ ] 🎓 Read [Next steps for AI engineers](12_ai_engineering_essentials/05_next_steps_for_ai_engineers.md)

---

## How to revise

Forgetting is normal. Revision is what makes it stick.

1. **The 1-3-7 rule.** Revisit each module **1 day**, **3 days** and **7 days** after finishing it. Each revision takes only 15–20 minutes.
2. **Revise by reading, not re-watching.** Open the module's `README.md`, read the *What / Why / How* of each topic, and try to explain it out loud in your own words.
3. **Run and predict.** Pick a random lesson file, read a block of code, **predict the output**, then run it.
4. **Re-solve, don't re-read.** Re-do 2–3 old assignment questions *without* looking at your previous answer.
5. **Make a cheat sheet.** Keep a file `my_notes.md` with one line per topic: the syntax and one example.
6. **Mix old with new.** Each new mini project automatically revises earlier modules.
7. **Weekly review (30 min).** Every weekend, skim the READMEs of everything you've learned so far and tick the [progress checklist](#progress-checklist).

---

## Contributing & adding new exercises

This repo is meant to grow as you learn. To add your own content:

**Add a new lesson file**
1. Put it in the right module folder and continue the numbering, e.g. `03_data_structures/07_deque.py`.
2. Start it with the standard docstring so it matches the other files:
   ```python
   """
   Topic: <Topic name>
   -------------------
   What is it?   <one or two simple sentences>
   Why need it?  <the problem it solves>
   Real world:   <where it's used in AI / real projects>

   Run me:  python <file_name>.py
   """
   ```
3. Keep it short, comment every important line, and make sure it runs on its own.
4. Add it to the module's `README.md` topic list.

**Add a new exercise**
1. Add the question to `assignments/<module>/questions.md` under the right level (🟢 / 🟡 / 🔴).
2. Add the solution to the matching file in `solutions/`, labelled with the question number (`# Q12`).
3. Run the solution file to check it works.

**Add a new mini project**
1. Create `assignments/mini_projects/0X_project_name/` with a `README.md` (task, requirements, hints, concepts) and a `solution/main.py`.
2. Add a row to the table in [`assignments/mini_projects/README.md`](assignments/mini_projects/README.md).

**Using Git & GitHub**
```bash
git checkout -b add-deque-lesson
git add .
git commit -m "Add deque lesson and exercises"
git push origin add-deque-lesson     # then open a Pull Request on GitHub
```

Style guidelines: simple over clever, meaningful names, one idea per file, and lots of comments.

---

<p align="center">
  <b>Happy learning! 🚀 Every expert was once a beginner.</b><br>
  If this repository helped you, consider giving it a ⭐ on GitHub.
</p>
