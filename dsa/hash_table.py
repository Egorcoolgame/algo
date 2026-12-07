"""Хэш-таблица."""


class HashTable:
    """Хэш-таблица с цепочками, расширяется при загрузке больше 0.75."""

    DEFAULT_CAPACITY = 8
    MAX_LOAD_FACTOR = 0.75

    def __init__(self, capacity=DEFAULT_CAPACITY):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    @property
    def capacity(self):
        """Число корзин."""
        return len(self._buckets)

    @property
    def load_factor(self):
        return self._size / len(self._buckets)

    def __len__(self):
        return self._size

    def __contains__(self, key):
        return any(k == key for k, _ in self._bucket(key))

    def __iter__(self):
        return self.keys()

    def __getitem__(self, key):
        for k, v in self._bucket(key):
            if k == key:
                return v
        raise KeyError(key)

    def __setitem__(self, key, value):
        self.put(key, value)

    def __delitem__(self, key):
        self.remove(key)

    def __repr__(self):
        pairs = ", ".join(f"{k!r}: {v!r}" for k, v in self.items())
        return f"HashTable({{{pairs}}})"

    def put(self, key, value):
        """Добавляет пару или обновляет значение существующего ключа."""
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > self.MAX_LOAD_FACTOR * len(self._buckets):
            self._rehash(2 * len(self._buckets))

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return default

    def remove(self, key):
        """Удаляет ключ и возвращает его значение, KeyError если ключа нет."""
        bucket = self._bucket(key)
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return v
        raise KeyError(key)

    def keys(self):
        for bucket in self._buckets:
            for k, _ in bucket:
                yield k

    def values(self):
        for bucket in self._buckets:
            for _, v in bucket:
                yield v

    def items(self):
        for bucket in self._buckets:
            yield from bucket

    def clear(self):
        self._buckets = [[] for _ in range(self.DEFAULT_CAPACITY)]
        self._size = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def _rehash(self, new_capacity):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(new_capacity)]
        for bucket in old_buckets:
            for k, v in bucket:
                self._bucket(k).append((k, v))
