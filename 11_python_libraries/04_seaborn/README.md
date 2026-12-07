# Seaborn

Beautiful statistical charts in one line.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 11_python_libraries/04_seaborn
python 01_seaborn_basics.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_seaborn_basics.py`](01_seaborn_basics.py) | Seaborn - Beautiful Statistical Charts |

---

### 1. Seaborn - Beautiful Statistical Charts

1. **What is it?** Seaborn is built on top of matplotlib. It makes nice charts from pandas DataFrames in ONE line.
2. **Why do we need it?** Faster, prettier charts for exploring data.
3. **How does it work?**
   ```python
   sns.heatmap(df.corr(), annot=True)
   ```
4. **Code example:** run [`01_seaborn_basics.py`](01_seaborn_basics.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/11_python_libraries/visualization/`](../../assignments/11_python_libraries/visualization/).
6. **Real-world usage:** A correlation heatmap is one of the first charts in any ML project.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/11_python_libraries/visualization/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../../README.md)
