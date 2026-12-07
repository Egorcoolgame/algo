"""Дек (двусторонняя очередь) на кольцевом буфере."""


class Deque:
    """Дек на кольцевом буфере: добавление и удаление с обоих концов за O(1)."""

    MIN_CAPACITY = 8

    def __init__(self, iterable=None):
        self._data = [None] * self.MIN_CAPACITY
        self._head = 0
        self._size = 0
        if iterable is not None:
            for item in iterable:
                self.push_back(item)

    def __len__(self):
        return self._size

    def __iter__(self):
        for i in range(self._size):
            yield self._data[(self._head + i) % len(self._data)]

    def __contains__(self, value):
        return any(item == value for item in self)

    def __repr__(self):
        return f"Deque({list(self)})"

    def __getitem__(self, index):
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("deque index out of range")
        return self._data[(self._head + index) % len(self._data)]

    def is_empty(self):
        return self._size == 0

    def push_back(self, value):
        if self._size == len(self._data):
            self._grow()
        self._data[(self._head + self._size) % len(self._data)] = value
        self._size += 1

    def push_front(self, value):
        if self._size == len(self._data):
            self._grow()
        self._head = (self._head - 1) % len(self._data)
        self._data[self._head] = value
        self._size += 1

    def pop_front(self):
        if self._size == 0:
            raise IndexError("pop from empty deque")
        value = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % len(self._data)
        self._size -= 1
        return value

    def pop_back(self):
        if self._size == 0:
            raise IndexError("pop from empty deque")
        index = (self._head + self._size - 1) % len(self._data)
        value = self._data[index]
        self._data[index] = None
        self._size -= 1
        return value

    def front(self):
        if self._size == 0:
            raise IndexError("front from empty deque")
        return self._data[self._head]

    def back(self):
        if self._size == 0:
            raise IndexError("back from empty deque")
        return self._data[(self._head + self._size - 1) % len(self._data)]

    def clear(self):
        self._data = [None] * self.MIN_CAPACITY
        self._head = 0
        self._size = 0

    def _grow(self):
        old = self._data
        new_data = [None] * (2 * len(old))
        for i in range(self._size):
            new_data[i] = old[(self._head + i) % len(old)]
        self._data = new_data
        self._head = 0
