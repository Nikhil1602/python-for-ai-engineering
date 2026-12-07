"""Q6 - using our package. Run from inside the solutions folder."""

from ml_helpers import accuracy, train_test_split

train, test = train_test_split(range(10), test_ratio=0.3)
print("Train:", train)
print("Test:", test)
print("Accuracy:", accuracy([1, 0, 1, 1], [1, 1, 1, 1]))
