"""Solutions: Visualization (Q1-Q7). Charts are shown AND saved in a 'plots' folder."""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

DATASETS = Path(__file__).resolve().parents[4] / "datasets"
PLOTS = Path(__file__).parent / "plots"
PLOTS.mkdir(exist_ok=True)
df = pd.read_csv(DATASETS / "house_prices.csv").dropna()

# Q1
x = np.arange(-10, 11)
plt.plot(x, x ** 2)
plt.title("y = x²"); plt.xlabel("x"); plt.ylabel("y")
plt.savefig(PLOTS / "q1_line.png"); plt.show()

# Q6 (includes Q2-Q5 as subplots)
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

df["location"].value_counts().plot(kind="bar", ax=axes[0, 0], title="Houses per location")   # Q2
sns.scatterplot(data=df, x="area_sqft", y="price", hue="location", ax=axes[0, 1])            # Q3
axes[0, 1].set_title("Area vs Price")
axes[1, 0].hist(df["price"], bins=15, edgecolor="black")                                      # Q4
axes[1, 0].set_title("Price distribution")
sns.boxplot(data=df, x="location", y="price", ax=axes[1, 1])                                  # Q5
axes[1, 1].set_title("Price by location")

plt.tight_layout()
plt.savefig(PLOTS / "house_dashboard.png"); plt.show()

# Q7
corr = df.drop(columns=["house_id"]).select_dtypes("number").corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation heatmap"); plt.tight_layout()
plt.savefig(PLOTS / "q7_heatmap.png"); plt.show()

print("Correlation with price:\n", corr["price"].sort_values(ascending=False).round(2))
# Answer: area_sqft is the feature most correlated with price.
