"""
Topic: Magic (Dunder) Methods
-----------------------------
What is it?   Special methods with double underscores, like __init__, __str__, __len__.
Why need it?  They let your objects work with Python's built-in features:
              print(), len(), +, ==, for loops ...
Real world:   PyTorch Datasets use __len__ and __getitem__ so you can do len(dataset)
              and dataset[0].

Run me:  python 06_magic_methods.py
"""

class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):                  # used by print()
        return f"Book: {self.title} ({self.pages} pages)"

    def __repr__(self):                 # used when inspecting in the console
        return f"Book({self.title!r}, {self.pages})"

    def __len__(self):                  # used by len()
        return self.pages

    def __eq__(self, other):            # used by ==
        return self.title == other.title

    def __add__(self, other):           # used by +
        return Book(f"{self.title} & {other.title}", self.pages + other.pages)


book1 = Book("Python Basics", 200)
book2 = Book("AI Basics", 300)

print(book1)                  # __str__
print(repr(book2))            # __repr__
print("Pages:", len(book1))   # __len__
print("Same book?", book1 == Book("Python Basics", 999))  # __eq__
print(book1 + book2)          # __add__


# Real-world style example: a tiny dataset class
class TinyDataset:
    def __init__(self, texts, labels):
        self.texts = texts
        self.labels = labels

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, index):       # used by dataset[index]
        return self.texts[index], self.labels[index]


dataset = TinyDataset(["good movie", "bad movie"], [1, 0])
print("Dataset size:", len(dataset))
print("First sample:", dataset[0])
for text, label in dataset:             # __getitem__ also makes it loopable
    print(text, "->", label)
