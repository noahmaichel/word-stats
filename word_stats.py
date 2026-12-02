"""Simple statistics about the words in a text."""

import re
from collections import Counter

WORD_PATTERN = re.compile(r"[a-zA-ZäöüÄÖÜß']+")
DEFAULT_TOP_WORD_COUNT = 3


def extract_words(text: str) -> list[str]:
    """Return the words in ``text``, lower-cased.

    >>> extract_words("Hello, hello World!")
    ['hello', 'hello', 'world']
    """

    found_words = WORD_PATTERN.findall(text)
    lower_case_words = []
    for word in found_words:
        lower_case_word = word.lower()
        lower_case_words.append(lower_case_word)
    return lower_case_words


def find_most_common_words(
    text: str, top_word_count: int = DEFAULT_TOP_WORD_COUNT
) -> list[tuple[str, int]]:
    """Return the most frequent words in ``text`` with their frequencies.

    >>> find_most_common_words("a b a c a b", 2)
    [('a', 3), ('b', 2)]
    """

    words = extract_words(text)
    word_frequencies = Counter(words)
    most_common_words = word_frequencies.most_common(top_word_count)
    return most_common_words


def calculate_average_word_length(text: str) -> float:
    """Return the mean word length in ``text``, or 0.0 if it has no words.

    >>> calculate_average_word_length("hi there")
    3.5
    """

    words = extract_words(text)
    has_no_words = len(words) == 0
    if has_no_words:
        return 0.0

    total_letter_count = 0
    for word in words:
        total_letter_count += len(word)
    average_word_length = total_letter_count / len(words)
    return average_word_length
