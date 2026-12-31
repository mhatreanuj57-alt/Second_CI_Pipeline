import importlib

import pytest

module = importlib.import_module("32_count_words")


@pytest.mark.parametrize("sentence, expected", [
    ("Python is easy to learn", 5),
    ("  hello   world  ", 2),
    ("one\ttwo\nthree", 3),
    ("Hello, world!", 2),
    ("", 0),
    (" \t\n ", 0),
])
def test_count_words(sentence, expected):
    assert module.count_words(sentence) == expected


def test_separate_words_across_mixed_line_endings():
    text = " one\r\ntwo\tthree  "
    assert module.count_words(text) == 3
