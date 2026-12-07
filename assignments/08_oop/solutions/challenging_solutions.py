"""Solutions: OOP - Challenging (Q7-Q8)"""

from collections import Counter
from dataclasses import dataclass


# Q7
@dataclass
class Product:
    name: str
    price: float


class Cart:
    def __init__(self):
        self.items = {}                    # name -> (product, quantity)

    def add(self, product, qty=1):
        if product.name in self.items:
            existing, old_qty = self.items[product.name]
            self.items[product.name] = (existing, old_qty + qty)
        else:
            self.items[product.name] = (product, qty)

    def remove(self, name):
        self.items.pop(name, None)

    def total(self):
        return sum(product.price * qty for product, qty in self.items.values())

    def __len__(self):
        return sum(qty for _, qty in self.items.values())


cart = Cart()
cart.add(Product("Notebook", 50), 3)
cart.add(Product("Pen", 10), 5)
cart.add(Product("Notebook", 50), 1)
cart.remove("Pen")
print(f"Items in cart: {len(cart)}, total: {cart.total()}")


# Q8
class Model:
    def fit(self, X, y):
        raise NotImplementedError

    def predict(self, X):
        raise NotImplementedError


class MeanRegressor(Model):
    def fit(self, X, y):
        self.mean_ = sum(y) / len(y)
        return self

    def predict(self, X):
        return [self.mean_ for _ in X]


class MajorityClassifier(Model):
    def fit(self, X, y):
        self.majority_ = Counter(y).most_common(1)[0][0]
        return self

    def predict(self, X):
        return [self.majority_ for _ in X]


X_train = [[1], [2], [3], [4]]
tasks = [
    (MeanRegressor(), [10, 20, 30, 40]),
    (MajorityClassifier(), ["cat", "dog", "cat", "cat"]),
]
for model, y_train in tasks:
    model.fit(X_train, y_train)                 # same method names...
    print(type(model).__name__, "->", model.predict([[5], [6]]))   # ...different behaviour
