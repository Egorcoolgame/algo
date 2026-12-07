"""Тесты LRU-кэша."""

import collections
import random

import pytest

from dsa import LRUCache


def test_invalid_capacity():
    with pytest.raises(ValueError):
        LRUCache(0)


def test_get_missing():
    cache = LRUCache(2)
    assert cache.get("x") is None
    assert cache.get("x", -1) == -1
    assert len(cache) == 0


def test_evicts_least_recently_used():
    cache = LRUCache(2)
    cache.put(1, "a")
    cache.put(2, "b")
    assert cache.get(1) == "a"
    cache.put(3, "c")
    assert 2 not in cache
    assert cache.get(1) == "a"
    assert cache.get(3) == "c"
    assert len(cache) == 2


def test_put_existing_updates_and_refreshes():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)
    cache.put("c", 3)
    assert "b" not in cache
    assert cache.get("a") == 10
    assert len(cache) == 2


def test_contains_does_not_refresh():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert "a" in cache
    cache.put("c", 3)
    assert "a" not in cache
    assert "b" in cache


def test_order_of_items():
    cache = LRUCache(3)
    for k in "abc":
        cache.put(k, k.upper())
    cache.get("a")
    assert list(cache.keys()) == ["a", "c", "b"]
    assert list(cache.items()) == [("a", "A"), ("c", "C"), ("b", "B")]


def test_capacity_one():
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)
    assert 1 not in cache
    assert cache.get(2) == 2


def test_remove_and_clear():
    cache = LRUCache(3)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.remove("a") == 1
    assert "a" not in cache
    with pytest.raises(KeyError):
        cache.remove("a")
    cache.clear()
    assert len(cache) == 0
    assert list(cache.items()) == []
    cache.put("z", 26)
    assert cache.get("z") == 26


class ReferenceLRU:
    """Эталонный LRU на OrderedDict."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.data = collections.OrderedDict()

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


@pytest.mark.parametrize("capacity", [1, 3, 10, 50])
def test_random_operations_match_reference(capacity):
    rng = random.Random(capacity)
    cache, model = LRUCache(capacity), ReferenceLRU(capacity)
    for step in range(3000):
        key = rng.randint(0, 60)
        if rng.random() < 0.5:
            cache.put(key, step)
            model.put(key, step)
        else:
            assert cache.get(key) == model.get(key)
        assert len(cache) == len(model.data) <= capacity
    assert list(cache.keys()) == list(reversed(model.data))
