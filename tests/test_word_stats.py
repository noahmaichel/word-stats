"""Tests for word_stats."""

import pytest

from word_stats import (
    calculate_average_word_length,
    extract_words,
    find_most_common_words,
)


def test_extract_words_ignores_punctuation_and_case() -> None:
    words = extract_words("Hello, hello World!")
    assert words == ["hello", "hello", "world"]


def test_extract_words_of_empty_text_is_empty() -> None:
    words = extract_words("")
    assert words == []


def test_find_most_common_words_orders_by_frequency() -> None:
    most_common_words = find_most_common_words("a b a c a b", 2)
    assert most_common_words == [("a", 3), ("b", 2)]


def test_calculate_average_word_length() -> None:
    average_word_length = calculate_average_word_length("hi there")
    assert average_word_length == pytest.approx(3.5)


def test_average_word_length_of_text_without_words_is_zero() -> None:
    average_word_length = calculate_average_word_length("!!! ...")
    assert average_word_length == 0.0
