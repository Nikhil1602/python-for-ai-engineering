# Object-Oriented Programming

Classes and objects - how every big AI library is designed.

Every topic follows the same pattern: **What is it? → Why do we need it? → How does it work? → Code example → Practice time → Real-world usage.**

## How to run the examples
```bash
cd 08_oop
python 01_classes_and_objects.py
```

## Topics

| # | File | Topic |
|---|------|-------|
| 1 | [`01_classes_and_objects.py`](01_classes_and_objects.py) | Classes and Objects |
| 2 | [`02_attributes_and_methods.py`](02_attributes_and_methods.py) | Instance vs Class Attributes, and Methods |
| 3 | [`03_inheritance.py`](03_inheritance.py) | Inheritance |
| 4 | [`04_encapsulation.py`](04_encapsulation.py) | Encapsulation |
| 5 | [`05_polymorphism.py`](05_polymorphism.py) | Polymorphism |
| 6 | [`06_magic_methods.py`](06_magic_methods.py) | Magic (Dunder) Methods |
| 7 | [`07_dataclasses.py`](07_dataclasses.py) | Dataclasses |

---

### 1. Classes and Objects

1. **What is it?** A CLASS is a blueprint. An OBJECT is a thing built from that blueprint. Class "Car"  ->  objects: my_car, your_car
2. **Why do we need it?** Group related data (attributes) and actions (methods) together.
3. **How does it work?**
   ```python
   class Dog:
       def __init__(self, name):
           self.name = name
       def bark(self):
           print(self.name, "says Woof")
   
   Dog("Bruno").bark()
   ```
4. **Code example:** run [`01_classes_and_objects.py`](01_classes_and_objects.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/08_oop/`](../assignments/08_oop/).
6. **Real-world usage:** In scikit-learn:  model = LinearRegression()   <- an object! model.fit(...)  and  model.predict(...)  are its methods.

---

### 2. Instance vs Class Attributes, and Methods

1. **What is it?** Instance attribute -> different for each object (self.balance) Class attribute    -> shared by ALL objects (bank_name)
2. **Why do we need it?** To decide which data is personal and which is shared.
3. **How does it work?**
   ```python
   class Account:
       bank = "PyBank"           # shared
       def __init__(self, owner):
           self.owner = owner    # per object
   ```
4. **Code example:** run [`02_attributes_and_methods.py`](02_attributes_and_methods.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/08_oop/`](../assignments/08_oop/).
6. **Real-world usage:** A Model class could share  framework = "pytorch"  but have its own weights.

---

### 3. Inheritance

1. **What is it?** A CHILD class gets everything from a PARENT class and can add or change things.
2. **Why do we need it?** Reuse code instead of copying it.
3. **How does it work?**
   ```python
   class Dog(Animal):
       def speak(self): print("Woof")
   ```
4. **Code example:** run [`03_inheritance.py`](03_inheritance.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/08_oop/`](../assignments/08_oop/).
6. **Real-world usage:** In PyTorch, every neural network inherits from  nn.Module. class MyModel(nn.Module): ...

---

### 4. Encapsulation

1. **What is it?** Hiding an object's internal data and only allowing access through methods.
2. **Why do we need it?** Protect data from being changed in invalid ways.
3. **How does it work?**
   ```python
   @property
   def marks(self): return self._marks
   ```
4. **Code example:** run [`04_encapsulation.py`](04_encapsulation.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/08_oop/`](../assignments/08_oop/).
6. **Real-world usage:** A model's internal weights shouldn't be edited by accident.

---

### 5. Polymorphism

1. **What is it?** Different classes share the SAME method name, but each does its own thing.
2. **Why do we need it?** You can write one piece of code that works with many types of objects.
3. **How does it work?**
   ```python
   for shape in [Circle(1), Square(2)]:
       print(shape.area())
   ```
4. **Code example:** run [`05_polymorphism.py`](05_polymorphism.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/08_oop/`](../assignments/08_oop/).
6. **Real-world usage:** Every scikit-learn model has .fit() and .predict(), so you can swap models without changing the rest of your code.

---

### 6. Magic (Dunder) Methods

1. **What is it?** Special methods with double underscores, like __init__, __str__, __len__.
2. **Why do we need it?** They let your objects work with Python's built-in features: print(), len(), +, ==, for loops ...
3. **How does it work?**
   ```python
   def __len__(self): return len(self.items)
   def __str__(self): return "My object"
   ```
4. **Code example:** run [`06_magic_methods.py`](06_magic_methods.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/08_oop/`](../assignments/08_oop/).
6. **Real-world usage:** PyTorch Datasets use __len__ and __getitem__ so you can do len(dataset) and dataset[0].

---

### 7. Dataclasses

1. **What is it?** A shortcut for classes that mainly STORE data. Python writes __init__, __repr__ and __eq__ for you.
2. **Why do we need it?** Less boilerplate code, cleaner configs and records.
3. **How does it work?**
   ```python
   @dataclass
   class Config:
       epochs: int = 10
   ```
4. **Code example:** run [`07_dataclasses.py`](07_dataclasses.py) and read the comments line by line.
5. **Practice time:** change the values in the file and re-run it, then try the related questions in [`assignments/08_oop/`](../assignments/08_oop/).
6. **Real-world usage:** Training configs, API request/response objects.

---

## ✅ Checklist before moving on

- [ ] I ran every file in this folder and read all the comments
- [ ] I changed some values and predicted the output before running
- [ ] I solved the Easy and Medium questions in `assignments/08_oop/`
- [ ] I tried at least one Challenging question

⬅️ [Back to the main README](../README.md)
