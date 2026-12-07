"""Тесты двусвязного списка."""

import random

import pytest

from dsa import LinkedList


def test_empty():
    lst = LinkedList()
    assert len(lst) == 0
    assert lst.is_empty()
    assert list(lst) == []
    with pytest.raises(IndexError):
        lst.pop_front()
    with pytest.raises(IndexError):
        lst.pop_back()
    with pytest.raises(IndexError):
        lst.front()
    with pytest.raises(IndexError):
        lst.back()


def test_push_and_pop_both_ends():
    lst = LinkedList()
    lst.push_back(2)
    lst.push_back(3)
    lst.push_front(1)
    assert list(lst) == [1, 2, 3]
    assert lst.front() == 1
    assert lst.back() == 3
    assert lst.pop_front() == 1
    assert lst.pop_back() == 3
    assert lst.pop_back() == 2
    assert lst.is_empty()
    lst.push_front(10)
    assert lst.front() == lst.back() == 10


def test_init_from_iterable_and_reversed():
    lst = LinkedList(range(5))
    assert list(lst) == [0, 1, 2, 3, 4]
    assert list(reversed(lst)) == [4, 3, 2, 1, 0]


def test_indexing():
    lst = LinkedList("abcde")
    assert lst[0] == "a"
    assert lst[4] == "e"
    assert lst[-1] == "e"
    assert lst[-5] == "a"
    lst[2] = "X"
    assert list(lst) == ["a", "b", "X", "d", "e"]
    with pytest.raises(IndexError):
        lst[5]
    with pytest.raises(IndexError):
        lst[-6]


def test_insert():
    lst = LinkedList([1, 3])
    lst.insert(1, 2)
    lst.insert(0, 0)
    lst.insert(4, 4)
    lst.insert(-1, 3.5)
    assert list(lst) == [0, 1, 2, 3, 3.5, 4]
    with pytest.raises(IndexError):
        lst.insert(100, 0)


def test_remove_and_find():
    lst = LinkedList([5, 1, 5, 2])
    assert lst.find(5) == 0
    assert lst.find(2) == 3
    assert lst.find(42) == -1
    assert 1 in lst
    assert 42 not in lst
    lst.remove(5)
    assert list(lst) == [1, 5, 2]
    assert lst.remove_at(-1) == 2
    assert list(lst) == [1, 5]
    with pytest.raises(ValueError):
        lst.remove(42)


def test_reverse():
    lst = LinkedList([1, 2, 3, 4])
    lst.reverse()
    assert list(lst) == [4, 3, 2, 1]
    assert lst.front() == 4
    assert lst.back() == 1
    assert list(reversed(lst)) == [1, 2, 3, 4]
    empty = LinkedList()
    empty.reverse()
    assert list(empty) == []


def test_equality_and_clear():
    assert LinkedList([1, 2]) == LinkedList([1, 2])
    assert LinkedList([1, 2]) != LinkedList([2, 1])
    lst = LinkedList([1, 2, 3])
    lst.clear()
    assert len(lst) == 0
    assert list(lst) == []


def test_random_operations_match_python_list():
    rng = random.Random(1)
    lst, model = LinkedList(), []
    for _ in range(3000):
        op = rng.choice(["push_front", "push_back", "pop_front", "pop_back", "insert", "remove_at"])
        if op == "push_front":
            x = rng.randint(0, 100)
            lst.push_front(x)
            model.insert(0, x)
        elif op == "push_back":
            x = rng.randint(0, 100)
            lst.push_back(x)
            model.append(x)
        elif op == "insert":
            i = rng.randint(0, len(model))
            lst.insert(i, -i)
            model.insert(i, -i)
        elif model:
            if op == "pop_front":
                assert lst.pop_front() == model.pop(0)
            elif op == "pop_back":
                assert lst.pop_back() == model.pop()
            else:
                i = rng.randrange(len(model))
                assert lst.remove_at(i) == model.pop(i)
        assert len(lst) == len(model)
    assert list(lst) == model
    assert list(reversed(lst)) == model[::-1]
