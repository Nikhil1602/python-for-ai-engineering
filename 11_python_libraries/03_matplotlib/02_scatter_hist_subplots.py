"""
Topic: Matplotlib - Scatter Plots, Histograms and Subplots
----------------------------------------------------------
What is it?   Scatter -> relationship between two numbers
              Histogram -> how values are spread out (distribution)
              Subplots -> several charts in one figure
Why need it?  The three most useful charts when exploring data for ML.
Real world:   "Does study time relate to exam score?"  -> scatter plot.

Run me:  python 02_scatter_hist_subplots.py
"""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

DATASETS = Path(__file__).resolve().parents[2] / "datasets"
PLOTS = Path(__file__).parent / "plots"
PLOTS.mkdir(exist_ok=True)

df = pd.read_csv(DATASETS / "students.csv").dropna()

# Create 1 row x 2 columns of charts
fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4))

# Scatter plot
left.scatter(df["study_hours"], df["final_score"], color="darkorange", alpha=0.7)
left.set_title("Study Hours vs Final Score")
left.set_xlabel("Study hours per day")
left.set_ylabel("Final score")

# Histogram
right.hist(df["final_score"], bins=8, color="seagreen", edgecolor="black")
right.set_title("Distribution of Final Scores")
right.set_xlabel("Final score")
right.set_ylabel("Number of students")

plt.tight_layout()            # stop labels from overlapping
plt.savefig(PLOTS / "scatter_and_histogram.png")
plt.show()

# Pandas can plot directly too (it uses matplotlib behind the scenes)
df.groupby("city")["final_score"].mean().plot(kind="bar", title="Average Score by City")
plt.ylabel("Average score")
plt.tight_layout()
plt.savefig(PLOTS / "pandas_bar.png")
plt.show()

print("Charts saved in:", PLOTS)
