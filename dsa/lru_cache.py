"""LRU-кэш."""


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """LRU-кэш на словаре и двусвязном списке, get и put за O(1)."""

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._nodes = {}
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    @property
    def capacity(self):
        return self._capacity

    def __len__(self):
        return len(self._nodes)

    def __contains__(self, key):
        """Проверка наличия без обновления порядка."""
        return key in self._nodes

    def __repr__(self):
        pairs = ", ".join(f"{k!r}: {v!r}" for k, v in self.items())
        return f"LRUCache(capacity={self._capacity}, {{{pairs}}})"

    def get(self, key, default=None):
        """Значение по ключу, ключ становится самым свежим."""
        node = self._nodes.get(key)
        if node is None:
            return default
        self._move_to_front(node)
        return node.value

    def put(self, key, value):
        """Кладёт значение, при переполнении вытесняет самый старый."""
        node = self._nodes.get(key)
        if node is not None:
            node.value = value
            self._move_to_front(node)
            return
        if len(self._nodes) == self._capacity:
            oldest = self._tail.prev
            self._unlink(oldest)
            del self._nodes[oldest.key]
        node = _Node(key, value)
        self._nodes[key] = node
        self._link_front(node)

    def remove(self, key):
        """Удаляет ключ и возвращает значение, KeyError если ключа нет."""
        node = self._nodes.pop(key)
        self._unlink(node)
        return node.value

    def items(self):
        """Пары (ключ, значение) от самого свежего к самому старому."""
        node = self._head.next
        while node is not self._tail:
            yield node.key, node.value
            node = node.next

    def keys(self):
        for key, _ in self.items():
            yield key

    def clear(self):
        self._nodes.clear()
        self._head.next = self._tail
        self._tail.prev = self._head

    def _link_front(self, node):
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node
        self._head.next = node

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = None

    def _move_to_front(self, node):
        self._unlink(node)
        self._link_front(node)
