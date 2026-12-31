import importlib

import pytest

module = importlib.import_module("38_missing_number_xor")


@pytest.mark.parametrize("numbers, expected", [
    ([1, 2, 4, 5], 3),
    ([2, 3, 4], 1),
    ([1, 2, 3], 4),
    ([5, 1, 4, 2], 3),
    ([1], 2),
    ([2], 1),
    ([], 1),
])
def test_missing_number_xor(numbers, expected):
    assert module.missing_number_xor(numbers) == expected


def test_find_every_omission_in_a_reversed_range():
    numbers = list(range(12, 0, -1))
    for n in numbers:
        assert module.missing_number_xor([x for x in numbers if x != n]) == n
    assert module.missing_number_xor([]) == 1
