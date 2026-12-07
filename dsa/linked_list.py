"""Двусвязный список."""


class _Node:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


class LinkedList:
    """Двусвязный список: операции с концами за O(1), доступ по индексу за O(n)."""

    def __init__(self, iterable=None):
        self._head = None
        self._tail = None
        self._size = 0
        if iterable is not None:
            for item in iterable:
                self.push_back(item)

    def __len__(self):
        return self._size

    def __iter__(self):
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __reversed__(self):
        node = self._tail
        while node is not None:
            yield node.value
            node = node.prev

    def __contains__(self, value):
        return self.find(value) != -1

    def __eq__(self, other):
        if not isinstance(other, LinkedList):
            return NotImplemented
        return len(self) == len(other) and all(a == b for a, b in zip(self, other))

    def __repr__(self):
        return f"LinkedList({list(self)})"

    def __getitem__(self, index):
        return self._node_at(index).value

    def __setitem__(self, index, value):
        self._node_at(index).value = value

    def is_empty(self):
        return self._size == 0

    def front(self):
        if self._head is None:
            raise IndexError("front from empty list")
        return self._head.value

    def back(self):
        if self._tail is None:
            raise IndexError("back from empty list")
        return self._tail.value

    def push_front(self, value):
        node = _Node(value, next=self._head)
        if self._head is None:
            self._tail = node
        else:
            self._head.prev = node
        self._head = node
        self._size += 1

    def push_back(self, value):
        node = _Node(value, prev=self._tail)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def pop_front(self):
        if self._head is None:
            raise IndexError("pop from empty list")
        node = self._head
        self._unlink(node)
        return node.value

    def pop_back(self):
        if self._tail is None:
            raise IndexError("pop from empty list")
        node = self._tail
        self._unlink(node)
        return node.value

    def insert(self, index, value):
        """Вставляет value на позицию index."""
        if index < 0:
            index += self._size
        if not 0 <= index <= self._size:
            raise IndexError("list index out of range")
        if index == 0:
            self.push_front(value)
        elif index == self._size:
            self.push_back(value)
        else:
            after = self._node_at(index)
            node = _Node(value, prev=after.prev, next=after)
            after.prev.next = node
            after.prev = node
            self._size += 1

    def remove_at(self, index):
        """Удаляет элемент по индексу и возвращает его."""
        node = self._node_at(index)
        self._unlink(node)
        return node.value

    def remove(self, value):
        """Удаляет первое вхождение value, ValueError если его нет."""
        node = self._head
        while node is not None:
            if node.value == value:
                self._unlink(node)
                return
            node = node.next
        raise ValueError(f"{value!r} not in list")

    def find(self, value):
        """Индекс первого вхождения value или -1."""
        for i, item in enumerate(self):
            if item == value:
                return i
        return -1

    def reverse(self):
        """Разворачивает список на месте за O(n)."""
        node = self._head
        while node is not None:
            node.prev, node.next = node.next, node.prev
            node = node.prev
        self._head, self._tail = self._tail, self._head

    def clear(self):
        self._head = self._tail = None
        self._size = 0

    def _node_at(self, index):
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("list index out of range")
        if index < self._size // 2:
            node = self._head
            for _ in range(index):
                node = node.next
        else:
            node = self._tail
            for _ in range(self._size - 1 - index):
                node = node.prev
        return node

    def _unlink(self, node):
        if node.prev is None:
            self._head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self._tail = node.prev
        else:
            node.next.prev = node.prev
        node.prev = node.next = None
        self._size -= 1
