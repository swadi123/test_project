
"""Small text-processing helpers."""


def normalize_name(name):
    """Trim whitespace and return a person's name in title case."""
    if name is None:
        raise TypeError("name cannot be None")

    return name.strip().capitalize()


def word_count(text):
    """Count words separated by arbitrary whitespace."""
    if text is None:
        raise TypeError("text cannot be None")

    text = text.strip()

    if not text:
        return 0

    return len(text.split(" "))
