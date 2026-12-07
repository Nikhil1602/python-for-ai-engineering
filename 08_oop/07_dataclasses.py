"""
Topic: Dataclasses
------------------
What is it?   A shortcut for classes that mainly STORE data.
              Python writes __init__, __repr__ and __eq__ for you.
Why need it?  Less boilerplate code, cleaner configs and records.
Real world:   Training configs, API request/response objects.

Run me:  python 07_dataclasses.py
"""

from dataclasses import dataclass, field, asdict


@dataclass
class TrainingConfig:
    model_name: str
    epochs: int = 10               # default values
    learning_rate: float = 0.001
    tags: list = field(default_factory=list)   # safe default for lists


config = TrainingConfig("text-classifier", epochs=5)
print(config)                      # nice automatic print
print("Epochs:", config.epochs)

config.tags.append("experiment-1")
print("As dict:", asdict(config))  # easy to save as JSON

print("Equal?", TrainingConfig("a") == TrainingConfig("a"))


@dataclass
class Point:
    x: float
    y: float

    def distance_from_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5


p = Point(3, 4)
print(p, "distance:", p.distance_from_origin())
