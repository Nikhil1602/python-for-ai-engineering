# Jupyter Notebook

## What is it?
A **notebook** (`.ipynb` file) mixes code, results, charts and notes in one document.
You run code in small pieces called **cells** and see the output right below each cell.

## Why do we need it?
- Perfect for **exploring data** step by step.
- Charts appear right inside the notebook.
- Most ML tutorials, Kaggle notebooks and research demos are notebooks.

## How to install and start
```bash
pip install notebook        # classic Jupyter Notebook
# or
pip install jupyterlab      # newer interface, same idea

jupyter notebook            # opens in your web browser
# or
jupyter lab
```
**VS Code users:** install the "Jupyter" extension and just open any `.ipynb` file.
**No install option:** upload the notebook to [Google Colab](https://colab.research.google.com).

## How does it work?
| Action | Shortcut |
|--------|----------|
| Run the current cell | `Shift + Enter` |
| New cell below | `B` (in command mode, press `Esc` first) |
| New cell above | `A` |
| Delete a cell | `D` `D` |
| Change cell to Markdown (notes) | `M` |
| Change cell to Code | `Y` |

**Two kinds of cells:**
- **Code** cells → Python code you run.
- **Markdown** cells → notes and headings, like this README.

> ⚠️ Cells share variables. If you run cells out of order you can get confusing results.
> When in doubt: **Kernel → Restart & Run All**.

## Practice time
1. Open `01_jupyter_intro.ipynb` and run every cell with `Shift + Enter`.
2. Add a new cell at the end that prints your name.
3. Add a Markdown cell with a heading `## My notes` and write one sentence.
4. Load `datasets/house_prices.csv` with pandas and show `df.describe()`.

## Real-world usage
Data scientists explore data and build first model versions in notebooks.
Once the code works, AI engineers usually move it into normal `.py` files
so it can be tested, reused and deployed.
