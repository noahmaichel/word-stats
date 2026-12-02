"""Simple statistics about the words in a text."""

import re
from collections import Counter

WORD_PATTERN = re.compile(r"[a-zA-ZäöüÄÖÜß']+")


def extract_words(text: str) -> list[str]:
    """Return the words in ``text``, lower-cased.

    >>> extract_words("Hello, hello World!")
    ['hello', 'hello', 'world']
    """
    return [word.lower() for word in WORD_PATTERN.findall(text)]


def most_common_words(text: str, count: int = 3) -> list[tuple[str, int]]:
    """Return the ``count`` most frequent words with their frequencies.

    >>> most_common_words("a b a c a b", 2)
    [('a', 3), ('b', 2)]
    """
    return Counter(extract_words(text)).most_common(count)


def average_word_length(text: str) -> float:
    """Return the mean length of the words in ``text``, or 0.0 if there are none.

    >>> average_word_length("hi there")
    3.5
    """
    words = extract_words(text)
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)
