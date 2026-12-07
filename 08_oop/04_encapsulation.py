"""
Topic: Encapsulation
--------------------
What is it?   Hiding an object's internal data and only allowing access through methods.
Why need it?  Protect data from being changed in invalid ways.
Real world:   A model's internal weights shouldn't be edited by accident.

Python convention:
    name      -> public    (use freely)
    _name     -> "private by agreement" (please don't touch from outside)
    __name    -> name-mangled (harder to access from outside)

Run me:  python 04_encapsulation.py
"""

class Student:
    def __init__(self, name, marks):
        self.name = name             # public
        self._marks = marks          # protected (convention)

    # @property lets you read a method like an attribute: student.marks
    @property
    def marks(self):
        return self._marks

    # A setter controls how the value is changed
    @marks.setter
    def marks(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Marks must be between 0 and 100")
        self._marks = value

    @property
    def passed(self):
        return self._marks >= 40


student = Student("Asha", 75)
print(student.name, student.marks, "Passed?", student.passed)

student.marks = 35                   # goes through the setter (validated)
print("Updated marks:", student.marks, "Passed?", student.passed)

try:
    student.marks = 150              # invalid -> rejected
except ValueError as error:
    print("Error:", error)


class SecretBox:
    def __init__(self):
        self.__secret = "AI is awesome"   # double underscore

    def reveal(self):
        return self.__secret


box = SecretBox()
print("Revealed:", box.reveal())
# print(box.__secret)  -> AttributeError
