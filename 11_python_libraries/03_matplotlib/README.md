# Matplotlib

Draw charts to see patterns in data.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 11_python_libraries/03_matplotlib
python 01_line_and_bar_charts.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_line_and_bar_charts.py`](01_line_and_bar_charts.py) | Matplotlib - Line and Bar Charts |
| 2 | [`02_scatter_hist_subplots.py`](02_scatter_hist_subplots.py) | Matplotlib - Scatter Plots, Histograms and Subplots |

---

### 1. Matplotlib - Line and Bar Charts

1. **What is it?** Matplotlib is Python's main library for drawing charts.
2. **Why do we need it?** A picture shows patterns that tables hide.
3. **How does it work?**
   ```python
   plt.plot(epochs, loss)
   plt.title("Loss"); plt.show()
   ```
4. **Code example:** run [`01_line_and_bar_charts.py`](01_line_and_bar_charts.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/visualization/`](../../assignments/11_python_libraries/visualization/).
6. **Real-world usage:** Plotting training loss over epochs to check if a model is learning.

---

### 2. Matplotlib - Scatter Plots, Histograms and Subplots

1. **What is it?** Scatter -> relationship between two numbers Histogram -> how values are spread out (distribution) Subplots -> several charts in one figure
2. **Why do we need it?** The three most useful charts when exploring data for ML.
3. **How does it work?**
   ```python
   fig, (ax1, ax2) = plt.subplots(1, 2)
   ax1.scatter(x, y); ax2.hist(values)
   ```
4. **Code example:** run [`02_scatter_hist_subplots.py`](02_scatter_hist_subplots.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/visualization/`](../../assignments/11_python_libraries/visualization/).
6. **Real-world usage:** "Does study time relate to exam score?"  -> scatter plot.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/11_python_libraries/visualization/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../../README.md)
