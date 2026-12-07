"""Small helpers for working with text."""


def clean_text(text):
    """Lowercase and strip extra spaces."""
    return " ".join(text.lower().split())


def count_words(text):
    """Return the number of words in the text."""
    return len(text.split())
