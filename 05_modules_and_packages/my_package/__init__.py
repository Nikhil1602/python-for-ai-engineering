"""
A PACKAGE is a folder of modules.
This __init__.py file tells Python "this folder is a package".
Whatever we import here becomes available as  my_package.something
"""

from .text_tools import clean_text, count_words
from .number_tools import normalize

__all__ = ["clean_text", "count_words", "normalize"]
