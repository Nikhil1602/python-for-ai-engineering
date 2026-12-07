"""
Topic: Modules and Importing
----------------------------
What is it?   A module is just a .py file with code you can reuse.
              import lets you use code from another module.
Why need it?  Don't reinvent the wheel - Python comes with many ready-made modules,
              and libraries like numpy and pandas are modules too.
Real world:   import numpy as np   /   from sklearn.linear_model import LinearRegression

Run me:  python 01_importing_modules.py
"""

# 1) Import a whole module
import math
print("Square root of 25:", math.sqrt(25))

# 2) Import with a short nickname (alias)
import random as rnd
print("Random number 1-10:", rnd.randint(1, 10))

# 3) Import only what you need
from datetime import date
print("Today is:", date.today())

# 4) Import several things
from math import pi, floor
print("Pi:", pi, "| floor(2.7):", floor(2.7))

# 5) See what is inside a module
print("Some names in math:", dir(math)[:10])

# Avoid:  from math import *   (it hides where names come from)
