"""Тесты хэш-таблицы."""

import random

import pytest

from dsa import HashTable


class BadHash:
    """Ключ с одинаковым хэшем для проверки коллизий."""

    def __init__(self, name):
        self.name = name

    def __hash__(self):
        return 42

    def __eq__(self, other):
        return isinstance(other, BadHash) and self.name == other.name


def test_empty():
    table = HashTable()
    assert len(table) == 0
    assert table.get("x") is None
    assert "x" not in table
    with pytest.raises(KeyError):
        table["x"]
    with pytest.raises(KeyError):
        table.remove("x")


def test_invalid_capacity():
    with pytest.raises(ValueError):
        HashTable(0)


def test_put_get_update():
    table = HashTable()
    table.put("one", 1)
    table["two"] = 2
    assert table.get("one") == 1
    assert table["two"] == 2
    assert table.get("three", 0) == 0
    table["one"] = 100
    assert table["one"] == 100
    assert len(table) == 2


def test_none_value_is_stored():
    table = HashTable()
    table["k"] = None
    assert "k" in table
    assert table["k"] is None
    assert len(table) == 1


def test_remove():
    table = HashTable()
    table["a"] = 1
    table["b"] = 2
    assert table.remove("a") == 1
    assert "a" not in table
    del table["b"]
    assert len(table) == 0
    with pytest.raises(KeyError):
        del table["b"]


def test_rehash_keeps_all_items():
    table = HashTable(capacity=2)
    for i in range(1000):
        table[i] = i * i
    assert len(table) == 1000
    assert table.capacity > 2
    assert table.load_factor <= HashTable.MAX_LOAD_FACTOR
    assert all(table[i] == i * i for i in range(1000))


def test_collisions():
    table = HashTable()
    keys = [BadHash(n) for n in "abcdef"]
    for i, key in enumerate(keys):
        table[key] = i
    assert len(table) == 6
    assert table[BadHash("c")] == 2
    table.remove(BadHash("c"))
    assert BadHash("c") not in table
    assert table[BadHash("d")] == 3


def test_keys_values_items_iter():
    table = HashTable()
    data = {"x": 1, "y": 2, "z": 3}
    for k, v in data.items():
        table[k] = v
    assert set(table.keys()) == set(data)
    assert set(table) == set(data)
    assert sorted(table.values()) == [1, 2, 3]
    assert dict(table.items()) == data


def test_clear():
    table = HashTable()
    for i in range(50):
        table[i] = i
    table.clear()
    assert len(table) == 0
    assert 1 not in table


def test_random_operations_match_dict():
    rng = random.Random(7)
    table, model = HashTable(), {}
    for step in range(5000):
        key = rng.choice([rng.randint(0, 500), f"key{rng.randint(0, 500)}"])
        if rng.random() < 0.6:
            table[key] = step
            model[key] = step
        elif key in model:
            assert table.remove(key) == model.pop(key)
        else:
            assert key not in table
        assert len(table) == len(model)
    assert dict(table.items()) == model
