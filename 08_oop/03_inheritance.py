"""
Topic: Inheritance
------------------
What is it?   A CHILD class gets everything from a PARENT class and can add or change things.
Why need it?  Reuse code instead of copying it.
Real world:   In PyTorch, every neural network inherits from  nn.Module.
              class MyModel(nn.Module): ...

Run me:  python 03_inheritance.py
"""

class Animal:                      # parent (base) class
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def speak(self):
        print(f"{self.name} makes a sound.")


class Dog(Animal):                 # child class inherits from Animal
    def speak(self):               # OVERRIDE the parent's method
        print(f"{self.name} says Woof!")


class Cat(Animal):
    def __init__(self, name, indoor):
        super().__init__(name)     # call the parent's __init__ first
        self.indoor = indoor       # then add something new

    def speak(self):
        print(f"{self.name} says Meow!")


dog = Dog("Bruno")
cat = Cat("Kitty", indoor=True)

dog.eat()           # inherited from Animal
dog.speak()         # Dog's own version
cat.speak()
print("Is Kitty indoor?", cat.indoor)

print("Is dog an Animal?", isinstance(dog, Animal))


# Real-world style example: a base model and specific models
class BaseModel:
    def __init__(self, name):
        self.name = name
        self.is_trained = False

    def train(self, data):
        print(f"Training {self.name} on {len(data)} samples...")
        self.is_trained = True

    def predict(self, x):
        raise NotImplementedError("Child classes must implement predict()")


class AlwaysYesModel(BaseModel):
    def predict(self, x):
        return "yes"


model = AlwaysYesModel("yes-model")
model.train([1, 2, 3])
print("Prediction:", model.predict(42))
