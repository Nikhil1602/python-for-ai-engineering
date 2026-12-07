"""
Topic: Packages
---------------
What is it?   A package is a FOLDER containing modules plus an __init__.py file.
Why need it?  To group related modules together.
Real world:   sklearn is a package: sklearn.model_selection, sklearn.metrics, ...

Folder layout:
    my_package/
        __init__.py
        text_tools.py
        number_tools.py

Run me:  python 03_using_my_package.py   (run from inside this folder)
"""

import my_package
from my_package.text_tools import count_words

print(my_package.clean_text("   Hello    AI   World  "))
print("Words:", count_words("Python is great for AI"))
print("Normalized:", my_package.normalize([10, 20, 30]))
