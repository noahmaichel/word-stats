"""Tests for word_stats."""

import pytest

from word_stats import (
    calculate_average_word_length,
    extract_words,
    find_most_common_words,
)


def test_extract_words_ignores_punctuation_and_case() -> None:
    """Punctuation is dropped and every word is lower-cased."""

    words = extract_words("Hello, hello World!")
    assert words == ["hello", "hello", "world"]


def test_extract_words_of_empty_text_is_empty() -> None:
    """An empty text has no words."""

    words = extract_words("")
    assert words == []


def test_find_most_common_words_orders_by_frequency() -> None:
    """The most frequent word comes first."""

    most_common_words = find_most_common_words("a b a c a b", 2)
    assert most_common_words == [("a", 3), ("b", 2)]


def test_calculate_average_word_length() -> None:
    """The average is the total letter count divided by the word count."""

    average_word_length = calculate_average_word_length("hi there")
    assert average_word_length == pytest.approx(3.5)


def test_calculate_average_word_length_of_text_without_words() -> None:
    """A text without words has an average word length of zero."""

    average_word_length = calculate_average_word_length("!!! ...")
    assert average_word_length == 0.0
