"""
Topic: Iterators
----------------
What is it?   An object you can step through ONE item at a time with next().
              Lists, strings, files and dicts are all "iterable".
Why need it?  It's how for-loops work behind the scenes, and it lets you handle
              data one piece at a time.
Real world:   DataLoaders in PyTorch are iterators that give one batch at a time.

Run me:  python 01_iterators.py
"""

fruits = ["apple", "banana", "mango"]

# iter() turns an iterable into an iterator; next() gets the next item
it = iter(fruits)
print(next(it))   # apple
print(next(it))   # banana
print(next(it))   # mango
# next(it) now would raise StopIteration -> that's how a for loop knows to stop

# A for loop does exactly this for you automatically:
for fruit in fruits:
    print("Loop:", fruit)


# Make your own iterator class (needs __iter__ and __next__)
class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


for number in CountDown(3):
    print("Countdown:", number)


# Real-world example: split data into batches
class BatchIterator:
    def __init__(self, data, batch_size):
        self.data = data
        self.batch_size = batch_size
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.data):
            raise StopIteration
        batch = self.data[self.position:self.position + self.batch_size]
        self.position += self.batch_size
        return batch


for batch in BatchIterator(list(range(10)), batch_size=4):
    print("Batch:", batch)
