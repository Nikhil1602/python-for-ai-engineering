"""
Topic: Matplotlib - Line and Bar Charts
---------------------------------------
What is it?   Matplotlib is Python's main library for drawing charts.
Why need it?  A picture shows patterns that tables hide.
Real world:   Plotting training loss over epochs to check if a model is learning.

Install: pip install matplotlib
Run me:  python 01_line_and_bar_charts.py
         (a window opens with each chart; close it to see the next one.
          The charts are also saved as PNG files in a "plots" folder.)
"""

from pathlib import Path
import matplotlib.pyplot as plt     # "plt" is the standard nickname

PLOTS = Path(__file__).parent / "plots"
PLOTS.mkdir(exist_ok=True)

# ---------- 1) Line chart: training loss over time ----------
epochs = [1, 2, 3, 4, 5, 6, 7, 8]
train_loss = [0.90, 0.70, 0.55, 0.45, 0.38, 0.33, 0.30, 0.28]
val_loss = [0.95, 0.75, 0.62, 0.55, 0.52, 0.51, 0.52, 0.54]

plt.figure(figsize=(7, 4))                     # width, height in inches
plt.plot(epochs, train_loss, marker="o", label="Training loss")
plt.plot(epochs, val_loss, marker="s", label="Validation loss")
plt.title("Model Loss per Epoch")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()                                   # show the labels
plt.grid(True, alpha=0.3)
plt.savefig(PLOTS / "line_chart.png")
plt.show()
# Tip: when validation loss goes UP while training loss goes DOWN,
# the model is "overfitting" (memorising instead of learning).

# ---------- 2) Bar chart: compare categories ----------
models = ["Logistic Reg.", "Decision Tree", "Random Forest"]
accuracy = [0.82, 0.78, 0.89]

plt.figure(figsize=(6, 4))
plt.bar(models, accuracy, color="steelblue")
plt.title("Model Accuracy Comparison")
plt.ylabel("Accuracy")
plt.ylim(0, 1)
for i, value in enumerate(accuracy):          # write the value on each bar
    plt.text(i, value + 0.02, f"{value:.0%}", ha="center")
plt.savefig(PLOTS / "bar_chart.png")
plt.show()

print("Charts saved in:", PLOTS)
