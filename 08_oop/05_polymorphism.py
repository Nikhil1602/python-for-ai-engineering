"""
Topic: Polymorphism
-------------------
What is it?   Different classes share the SAME method name, but each does its own thing.
Why need it?  You can write one piece of code that works with many types of objects.
Real world:   Every scikit-learn model has .fit() and .predict(), so you can swap
              models without changing the rest of your code.

Run me:  python 05_polymorphism.py
"""

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


shapes = [Circle(1), Rectangle(2, 3), Triangle(4, 5)]

# The same line works for every shape!
for shape in shapes:
    print(f"{type(shape).__name__} area: {shape.area():.2f}")


# Real-world style example: swap "models" freely
class MeanModel:
    def predict(self, numbers):
        return sum(numbers) / len(numbers)


class MaxModel:
    def predict(self, numbers):
        return max(numbers)


data = [3, 7, 5]
for model in [MeanModel(), MaxModel()]:
    print(type(model).__name__, "predicts", model.predict(data))
