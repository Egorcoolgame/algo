"""Тесты АВЛ-дерева."""

import math
import random

import pytest

from dsa import AVLTree


def check_invariants(tree):
    """Проверяет порядок ключей, высоты и баланс дерева."""

    def walk(node, lo, hi):
        if node is None:
            return 0, 0
        assert lo is None or lo < node.key
        assert hi is None or node.key < hi
        left_h, left_n = walk(node.left, lo, node.key)
        right_h, right_n = walk(node.right, node.key, hi)
        assert abs(left_h - right_h) <= 1, f"узел {node.key} разбалансирован"
        assert node.height == 1 + max(left_h, right_h)
        return node.height, left_n + right_n + 1

    _, count = walk(tree._root, None, None)
    assert count == len(tree)
    return count


def test_empty():
    tree = AVLTree()
    assert len(tree) == 0
    assert tree.is_empty()
    assert tree.height == 0
    assert list(tree) == []
    assert 1 not in tree
    with pytest.raises(KeyError):
        tree.remove(1)
    with pytest.raises(ValueError):
        tree.min()
    with pytest.raises(ValueError):
        tree.max()


def test_insert_and_search():
    tree = AVLTree()
    for key in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(key, str(key))
    assert len(tree) == 7
    assert list(tree) == [20, 30, 40, 50, 60, 70, 80]
    assert 40 in tree
    assert 45 not in tree
    assert tree[60] == "60"
    assert tree.get(45) is None
    assert tree.get(45, "нет") == "нет"
    assert tree.min() == 20
    assert tree.max() == 80
    with pytest.raises(KeyError):
        tree[45]
    check_invariants(tree)


def test_update_existing_key():
    tree = AVLTree()
    tree["a"] = 1
    tree["a"] = 2
    assert len(tree) == 1
    assert tree["a"] == 2


@pytest.mark.parametrize(
    "keys",
    [
        [3, 2, 1],
        [1, 2, 3],
        [3, 1, 2],
        [1, 3, 2],
    ],
)
def test_rotations(keys):
    tree = AVLTree(keys)
    assert tree._root.key == 2
    assert tree.height == 2
    check_invariants(tree)


def test_sorted_insert_stays_balanced():
    n = 1000
    tree = AVLTree(range(n))
    check_invariants(tree)
    assert tree.height <= 1.45 * math.log2(n + 2)
    assert list(tree) == list(range(n))


def test_remove_leaf_one_child_two_children():
    tree = AVLTree([50, 30, 70, 20, 40, 60, 80, 10])
    tree.remove(10)
    tree.remove(20)
    tree.insert(65)
    tree.remove(60)
    tree.remove(50)
    assert list(tree) == [30, 40, 65, 70, 80]
    check_invariants(tree)
    del tree[30]
    assert 30 not in tree
    check_invariants(tree)


def test_items_and_clear():
    tree = AVLTree()
    for key in "dbacfeg":
        tree[key] = ord(key)
    assert list(tree.items()) == [(c, ord(c)) for c in "abcdefg"]
    tree.clear()
    assert len(tree) == 0
    assert list(tree) == []


def test_random_operations_match_dict():
    rng = random.Random(4)
    tree, model = AVLTree(), {}
    for step in range(4000):
        key = rng.randint(0, 300)
        if rng.random() < 0.6:
            tree.insert(key, step)
            model[key] = step
        elif key in model:
            tree.remove(key)
            del model[key]
        else:
            with pytest.raises(KeyError):
                tree.remove(key)
        if step % 200 == 0:
            check_invariants(tree)
    check_invariants(tree)
    assert list(tree.items()) == sorted(model.items())
