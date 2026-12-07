"""Тесты дека."""

import collections
import random

import pytest

from dsa import Deque


def test_empty():
    d = Deque()
    assert len(d) == 0
    assert d.is_empty()
    for method in (d.pop_front, d.pop_back, d.front, d.back):
        with pytest.raises(IndexError):
            method()


def test_push_pop_both_ends():
    d = Deque()
    d.push_back(2)
    d.push_front(1)
    d.push_back(3)
    assert list(d) == [1, 2, 3]
    assert d.front() == 1
    assert d.back() == 3
    assert d.pop_front() == 1
    assert d.pop_back() == 3
    assert d.pop_back() == 2
    assert d.is_empty()


def test_works_as_queue_and_stack():
    q = Deque()
    for i in range(20):
        q.push_back(i)
    assert [q.pop_front() for _ in range(20)] == list(range(20))
    s = Deque()
    for i in range(20):
        s.push_back(i)
    assert [s.pop_back() for _ in range(20)] == list(range(19, -1, -1))


def test_wraparound_and_growth():
    d = Deque()
    for i in range(6):
        d.push_back(i)
    for _ in range(5):
        d.pop_front()
    for i in range(6, 30):
        d.push_back(i)
    for i in range(-1, -6, -1):
        d.push_front(i)
    assert list(d) == list(range(-5, 0)) + list(range(5, 30))


def test_indexing_and_contains():
    d = Deque("abc")
    d.push_front("z")
    assert d[0] == "z"
    assert d[-1] == "c"
    assert d[2] == "b"
    assert "a" in d
    assert "q" not in d
    with pytest.raises(IndexError):
        d[4]
    with pytest.raises(IndexError):
        d[-5]


def test_clear():
    d = Deque(range(100))
    d.clear()
    assert len(d) == 0
    d.push_back(1)
    assert list(d) == [1]


def test_random_operations_match_collections_deque():
    rng = random.Random(3)
    d, model = Deque(), collections.deque()
    for _ in range(5000):
        op = rng.choice(["push_front", "push_back", "pop_front", "pop_back"])
        if op == "push_front":
            x = rng.randint(0, 1000)
            d.push_front(x)
            model.appendleft(x)
        elif op == "push_back":
            x = rng.randint(0, 1000)
            d.push_back(x)
            model.append(x)
        elif model:
            if op == "pop_front":
                assert d.pop_front() == model.popleft()
            else:
                assert d.pop_back() == model.pop()
        assert len(d) == len(model)
        if model:
            assert d.front() == model[0]
            assert d.back() == model[-1]
    assert list(d) == list(model)
