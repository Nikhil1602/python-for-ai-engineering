"""
Topic: Generators
-----------------
What is it?   A function that uses  yield  to give values one at a time.
              It's the EASY way to make an iterator.
Why need it?  Saves memory: values are created only when needed,
              instead of building a giant list all at once.
Real world:   Reading a huge dataset line by line; streaming LLM responses token by token.

Run me:  python 02_generators.py
"""

# A normal function returns once. A generator can yield many times.
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number          # pause here and hand back a value
        number += 1           # continue from here on the next request


for n in count_up_to(3):
    print("Generated:", n)

gen = count_up_to(2)
print(next(gen), next(gen))


# The batch example from 01_iterators.py - much shorter as a generator!
def make_batches(data, batch_size):
    for start in range(0, len(data), batch_size):
        yield data[start:start + batch_size]


for batch in make_batches(list(range(10)), 4):
    print("Batch:", batch)


# Generator expressions: like list comprehensions but with ( )
squares_list = [n * n for n in range(5)]      # whole list in memory
squares_gen = (n * n for n in range(5))       # created on demand
print("List:", squares_list)
print("Generator total:", sum(squares_gen))

# Memory comparison
import sys
print("Size of list of 1 million:", sys.getsizeof([n for n in range(1_000_000)]), "bytes")
print("Size of generator:        ", sys.getsizeof((n for n in range(1_000_000))), "bytes")


# Real-world example: fake "streaming" of an AI response
def stream_response(text):
    for word in text.split():
        yield word


for token in stream_response("Generators make streaming responses easy"):
    print(token, end=" ")
print()
