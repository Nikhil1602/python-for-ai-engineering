# Assignments: Matplotlib & Seaborn
Lessons: `11_python_libraries/03_matplotlib/` and `04_seaborn/` · Dataset: `datasets/house_prices.csv`

## 🟢 Easy
1. Plot a line chart of `y = x²` for x from −10 to 10. Add a title and axis labels.
2. Make a bar chart of the number of houses per `location`.

## 🟡 Medium
3. Scatter plot of `area_sqft` vs `price`, coloured by `location` (seaborn `hue=`).
4. Histogram of `price` with 15 bins.
5. Box plot of `price` per `location`.

## 🔴 Challenging
6. Create one figure with 2×2 subplots containing charts 2–5. Use `plt.tight_layout()` and save it as `house_dashboard.png`.
7. Draw a correlation heatmap of the numeric columns. Which feature is most correlated with `price`? Write the answer as a comment.

### 🤖 AI connection
Before training a model, these charts tell you which features matter and whether there are outliers.
