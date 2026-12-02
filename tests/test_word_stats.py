"""Tests for word_stats."""

import pytest

from word_stats import average_word_length, extract_words, most_common_words


def test_extract_words_ignores_punctuation_and_case():
    assert extract_words("Hello, hello World!") == ["hello", "hello", "world"]


def test_extract_words_of_empty_text_is_empty():
    assert extract_words("") == []


def test_most_common_words_orders_by_frequency():
    assert most_common_words("a b a c a b", 2) == [("a", 3), ("b", 2)]


def test_average_word_length():
    assert average_word_length("hi there") == pytest.approx(3.5)


def test_average_word_length_of_text_without_words_is_zero():
    assert average_word_length("!!! ...") == 0.0
