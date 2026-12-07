"""Тесты сортировок."""

import random

import pytest

from dsa import bubble_sort, quick_sort

SORTS = [bubble_sort, quick_sort]


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize(
    "data",
    [
        [],
        [1],
        [2, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 3, 3, 3],
        [3, -1, 0, -1, 2, 3, 0],
        [0.5, -2.25, 1e9, -1e9, 0.0],
    ],
)
def test_small_cases(sort, data):
    assert sort(data) == sorted(data)


@pytest.mark.parametrize("sort", SORTS)
def test_does_not_modify_input(sort):
    data = [3, 1, 2]
    result = sort(data)
    assert data == [3, 1, 2]
    assert result == [1, 2, 3]
    assert result is not data


@pytest.mark.parametrize("sort", SORTS)
def test_accepts_any_iterable(sort):
    assert sort((3, 1, 2)) == [1, 2, 3]
    assert sort("dcba") == ["a", "b", "c", "d"]
    assert sort(x for x in [2, 1]) == [1, 2]


@pytest.mark.parametrize("sort", SORTS)
def test_key(sort):
    words = ["banana", "kiwi", "apple", "fig"]
    assert sort(words, key=len) == ["fig", "kiwi", "apple", "banana"]
    assert sort([1, -5, 3, -2], key=abs) == [1, -2, 3, -5]


def test_bubble_sort_is_stable():
    pairs = [(2, "a"), (1, "b"), (2, "c"), (1, "d")]
    assert bubble_sort(pairs, key=lambda p: p[0]) == [(1, "b"), (1, "d"), (2, "a"), (2, "c")]


@pytest.mark.parametrize("sort", SORTS)
def test_random_arrays(sort):
    rng = random.Random(5)
    for _ in range(50):
        n = rng.randint(0, 200)
        data = [rng.randint(-50, 50) for _ in range(n)]
        assert sort(data) == sorted(data)


def test_quick_sort_large_inputs():
    rng = random.Random(6)
    data = [rng.randint(-10**6, 10**6) for _ in range(50_000)]
    assert quick_sort(data) == sorted(data)
    assert quick_sort(range(50_000)) == list(range(50_000))
    assert quick_sort([7] * 50_000) == [7] * 50_000
