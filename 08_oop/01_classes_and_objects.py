"""
Topic: Classes and Objects
--------------------------
What is it?   A CLASS is a blueprint. An OBJECT is a thing built from that blueprint.
              Class "Car"  ->  objects: my_car, your_car
Why need it?  Group related data (attributes) and actions (methods) together.
Real world:   In scikit-learn:  model = LinearRegression()   <- an object!
              model.fit(...)  and  model.predict(...)  are its methods.

Run me:  python 01_classes_and_objects.py
"""

class Dog:
    # __init__ runs automatically when a new object is created.
    # self = "this particular object".
    def __init__(self, name, age):
        self.name = name      # attribute (data stored in the object)
        self.age = age

    # A method = a function that belongs to the class
    def bark(self):
        print(f"{self.name} says Woof!")

    def describe(self):
        return f"{self.name} is {self.age} years old."


# Create objects (instances)
dog1 = Dog("Bruno", 3)
dog2 = Dog("Tommy", 5)

dog1.bark()
dog2.bark()
print(dog1.describe())

# Read and change attributes
print("Dog 2's name:", dog2.name)
dog2.age = 6
print(dog2.describe())

print("Type of dog1:", type(dog1))
