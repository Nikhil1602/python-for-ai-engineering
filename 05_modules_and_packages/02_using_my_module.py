"""
Topic: Creating and Using Your Own Module
-----------------------------------------
What is it?   Put functions in a .py file (my_math_utils.py) and import them elsewhere.
Why need it?  Keeps big projects organised: one file for data loading,
              one for training, one for utilities...
Real world:   Every AI project has files like utils.py, data.py, model.py.

Run me:  python 02_using_my_module.py   (run from inside this folder)
"""

import my_math_utils
from my_math_utils import circle_area

print("Using our module:", my_math_utils.add(10, 5))
print("Circle area with radius 2:", round(circle_area(2), 2))
print("PI from our module:", my_math_utils.PI)

# __name__ is "__main__" when a file is run directly,
# and the module's name when it is imported.
print("This file's __name__:", __name__)
print("Module's __name__:", my_math_utils.__name__)
