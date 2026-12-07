"""
Topic: Seaborn - Beautiful Statistical Charts
---------------------------------------------
What is it?   Seaborn is built on top of matplotlib. It makes nice charts
              from pandas DataFrames in ONE line.
Why need it?  Faster, prettier charts for exploring data.
Real world:   A correlation heatmap is one of the first charts in any ML project.

Install: pip install seaborn
Run me:  python 01_seaborn_basics.py
"""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns       # "sns" is the standard nickname

DATASETS = Path(__file__).resolve().parents[2] / "datasets"
PLOTS = Path(__file__).parent / "plots"
PLOTS.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")       # a clean look for every chart
df = pd.read_csv(DATASETS / "students.csv").dropna()

# 1) Count plot: how many items in each category
sns.countplot(data=df, x="city", hue="passed")
plt.title("Passed / Failed per City")
plt.savefig(PLOTS / "countplot.png")
plt.show()

# 2) Box plot: compare distributions between groups
sns.boxplot(data=df, x="city", y="final_score")
plt.title("Final Score by City")
plt.savefig(PLOTS / "boxplot.png")
plt.show()

# 3) Scatter plot with a trend line
sns.regplot(data=df, x="study_hours", y="final_score")
plt.title("More Study Hours -> Higher Score?")
plt.savefig(PLOTS / "regplot.png")
plt.show()

# 4) Correlation heatmap
correlation = df.select_dtypes("number").corr()
sns.heatmap(correlation, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(PLOTS / "heatmap.png")
plt.show()

# 5) Histogram with a smooth curve
sns.histplot(data=df, x="final_score", kde=True)
plt.title("Score Distribution")
plt.savefig(PLOTS / "histplot.png")
plt.show()

print("Charts saved in:", PLOTS)
