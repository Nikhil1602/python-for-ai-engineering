import random


def train_test_split(data, test_ratio=0.2, seed=42):
    items = list(data)                  # copy so we don't change the original
    random.Random(seed).shuffle(items)
    split_at = int(len(items) * (1 - test_ratio))
    return items[:split_at], items[split_at:]
