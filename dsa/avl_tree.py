"""АВЛ-дерево."""


class _Node:
    __slots__ = ("key", "value", "left", "right", "height")

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


def _height(node):
    return node.height if node is not None else 0


def _update_height(node):
    node.height = 1 + max(_height(node.left), _height(node.right))


def _balance_factor(node):
    return _height(node.left) - _height(node.right)


def _rotate_right(y):
    x = y.left
    y.left = x.right
    x.right = y
    _update_height(y)
    _update_height(x)
    return x


def _rotate_left(x):
    y = x.right
    x.right = y.left
    y.left = x
    _update_height(x)
    _update_height(y)
    return y


def _rebalance(node):
    """Балансирует узел поворотами и возвращает новый корень поддерева."""
    _update_height(node)
    balance = _balance_factor(node)
    if balance > 1:
        if _balance_factor(node.left) < 0:
            node.left = _rotate_left(node.left)
        return _rotate_right(node)
    if balance < -1:
        if _balance_factor(node.right) > 0:
            node.right = _rotate_right(node.right)
        return _rotate_left(node)
    return node


class AVLTree:
    """АВЛ-дерево ключ -> значение, вставка, удаление и поиск за O(log n)."""

    def __init__(self, keys=None):
        self._root = None
        self._size = 0
        if keys is not None:
            for key in keys:
                self.insert(key)

    def __len__(self):
        return self._size

    def __contains__(self, key):
        return self._find(key) is not None

    def __iter__(self):
        for key, _ in self.items():
            yield key

    def __getitem__(self, key):
        node = self._find(key)
        if node is None:
            raise KeyError(key)
        return node.value

    def __setitem__(self, key, value):
        self.insert(key, value)

    def __delitem__(self, key):
        self.remove(key)

    def __repr__(self):
        return f"AVLTree({list(self)})"

    @property
    def height(self):
        return _height(self._root)

    def is_empty(self):
        return self._size == 0

    def insert(self, key, value=None):
        """Добавляет ключ. Если ключ уже есть — обновляет значение."""
        self._root = self._insert(self._root, key, value)

    def remove(self, key):
        """Удаляет ключ, KeyError если его нет."""
        self._root = self._remove(self._root, key)
        self._size -= 1

    def get(self, key, default=None):
        node = self._find(key)
        return node.value if node is not None else default

    def min(self):
        if self._root is None:
            raise ValueError("min of empty tree")
        node = self._root
        while node.left is not None:
            node = node.left
        return node.key

    def max(self):
        if self._root is None:
            raise ValueError("max of empty tree")
        node = self._root
        while node.right is not None:
            node = node.right
        return node.key

    def items(self):
        """Пары (ключ, значение) по возрастанию ключа."""
        stack = []
        node = self._root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.key, node.value
            node = node.right

    def clear(self):
        self._root = None
        self._size = 0

    def _find(self, key):
        node = self._root
        while node is not None:
            if key < node.key:
                node = node.left
            elif node.key < key:
                node = node.right
            else:
                return node
        return None

    def _insert(self, node, key, value):
        if node is None:
            self._size += 1
            return _Node(key, value)
        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif node.key < key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value
            return node
        return _rebalance(node)

    def _remove(self, node, key):
        if node is None:
            raise KeyError(key)
        if key < node.key:
            node.left = self._remove(node.left, key)
        elif node.key < key:
            node.right = self._remove(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key, node.value = successor.key, successor.value
            node.right = self._remove_min(node.right)
        return _rebalance(node)

    def _remove_min(self, node):
        if node.left is None:
            return node.right
        node.left = self._remove_min(node.left)
        return _rebalance(node)
