"""Динамический массив."""


class DynamicArray:
    """Динамический массив: ёмкость удваивается при заполнении, доступ по индексу за O(1)."""

    MIN_CAPACITY = 4

    def __init__(self, iterable=None):
        self._capacity = self.MIN_CAPACITY
        self._data = [None] * self._capacity
        self._size = 0
        if iterable is not None:
            for item in iterable:
                self.append(item)

    @property
    def capacity(self):
        return self._capacity

    def __len__(self):
        return self._size

    def __iter__(self):
        for i in range(self._size):
            yield self._data[i]

    def __contains__(self, value):
        return self.index_of(value) != -1

    def __eq__(self, other):
        if not isinstance(other, DynamicArray):
            return NotImplemented
        return len(self) == len(other) and all(a == b for a, b in zip(self, other))

    def __repr__(self):
        return f"DynamicArray({list(self)})"

    def __getitem__(self, index):
        return self._data[self._check_index(index)]

    def __setitem__(self, index, value):
        self._data[self._check_index(index)] = value

    def is_empty(self):
        return self._size == 0

    def append(self, value):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = value
        self._size += 1

    def insert(self, index, value):
        """Вставляет value на позицию index."""
        if index < 0:
            index += self._size
        if not 0 <= index <= self._size:
            raise IndexError("array index out of range")
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def pop(self, index=-1):
        """Удаляет и возвращает элемент (по умолчанию последний)."""
        if self._size == 0:
            raise IndexError("pop from empty array")
        index = self._check_index(index)
        value = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._size -= 1
        self._data[self._size] = None
        if self._capacity > self.MIN_CAPACITY and self._size <= self._capacity // 4:
            self._resize(max(self.MIN_CAPACITY, self._capacity // 2))
        return value

    def remove(self, value):
        """Удаляет первое вхождение value, ValueError если его нет."""
        index = self.index_of(value)
        if index == -1:
            raise ValueError(f"{value!r} not in array")
        self.pop(index)

    def index_of(self, value):
        """Индекс первого вхождения value или -1."""
        for i in range(self._size):
            if self._data[i] == value:
                return i
        return -1

    def clear(self):
        self._capacity = self.MIN_CAPACITY
        self._data = [None] * self._capacity
        self._size = 0

    def _check_index(self, index):
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("array index out of range")
        return index

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity
