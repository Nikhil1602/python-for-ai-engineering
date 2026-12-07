"""Small helpers for working with numbers."""


def normalize(values):
    """Scale a list of numbers to the range 0..1 (min-max scaling)."""
    low, high = min(values), max(values)
    if high == low:
        return [0.0 for _ in values]
    return [(v - low) / (high - low) for v in values]
