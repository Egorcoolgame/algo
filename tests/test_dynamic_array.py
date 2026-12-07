"""Тесты динамического массива."""

import random

import pytest

from dsa import DynamicArray


def test_empty():
    arr = DynamicArray()
    assert len(arr) == 0
    assert arr.is_empty()
    assert arr.capacity == DynamicArray.MIN_CAPACITY
    with pytest.raises(IndexError):
        arr.pop()
    with pytest.raises(IndexError):
        arr[0]


def test_append_and_index():
    arr = DynamicArray()
    for i in range(10):
        arr.append(i * i)
    assert len(arr) == 10
    assert arr[0] == 0
    assert arr[3] == 9
    assert arr[-1] == 81
    arr[3] = -1
    assert arr[3] == -1
    with pytest.raises(IndexError):
        arr[10]
    with pytest.raises(IndexError):
        arr[-11] = 0


def test_capacity_grows_and_shrinks():
    arr = DynamicArray()
    for i in range(4):
        arr.append(i)
    assert arr.capacity == 4
    arr.append(4)
    assert arr.capacity == 8
    for i in range(5, 17):
        arr.append(i)
    assert arr.capacity == 32
    while len(arr) > 1:
        arr.pop()
    assert arr.capacity == DynamicArray.MIN_CAPACITY
    assert list(arr) == [0]


def test_insert():
    arr = DynamicArray([1, 3])
    arr.insert(1, 2)
    arr.insert(0, 0)
    arr.insert(len(arr), 4)
    arr.insert(-1, 3.5)
    assert list(arr) == [0, 1, 2, 3, 3.5, 4]
    with pytest.raises(IndexError):
        arr.insert(100, 0)


def test_pop_and_remove():
    arr = DynamicArray([10, 20, 30, 20])
    assert arr.pop() == 20
    assert arr.pop(0) == 10
    assert list(arr) == [20, 30]
    arr.remove(30)
    assert list(arr) == [20]
    with pytest.raises(ValueError):
        arr.remove(30)


def test_index_of_contains_eq_clear():
    arr = DynamicArray("hello")
    assert arr.index_of("l") == 2
    assert arr.index_of("z") == -1
    assert "o" in arr
    assert "z" not in arr
    assert arr == DynamicArray("hello")
    assert arr != DynamicArray("help")
    arr.clear()
    assert len(arr) == 0
    assert arr.capacity == DynamicArray.MIN_CAPACITY


def test_random_operations_match_python_list():
    rng = random.Random(2)
    arr, model = DynamicArray(), []
    for _ in range(3000):
        op = rng.choice(["append", "append", "insert", "pop", "pop_at", "set"])
        if op == "append":
            x = rng.random()
            arr.append(x)
            model.append(x)
        elif op == "insert":
            i = rng.randint(0, len(model))
            arr.insert(i, i)
            model.insert(i, i)
        elif model:
            i = rng.randrange(len(model))
            if op == "pop":
                assert arr.pop() == model.pop()
            elif op == "pop_at":
                assert arr.pop(i) == model.pop(i)
            else:
                arr[i] = -i
                model[i] = -i
        assert len(arr) == len(model)
        assert len(arr) <= arr.capacity
    assert list(arr) == model
