class DynamicArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._array = [None] * self._capacity

    def append(self, value):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._array[self._size] = value
        self._size += 1

    def _resize(self, new_capacity):
        new_array = [None] * new_capacity
        for i in range(self._size):
            new_array[i] = self._array[i]
        self._array = new_array
        self._capacity = new_capacity

    def get(self, index):
        if 0 <= index < self._size:
            return self._array[index]
        return None

    def remove(self):
        if self._size > 0:
            self._size -= 1
            self._array[self._size] = None
            if self._size > 0 and self._size == self._capacity // 4:
                self._resize(max(1, self._capacity // 2))

    def size(self):
        return self._size

    def capacity(self):
        return self._capacity

    def __str__(self):
        return '[' + ', '.join(str(self._array[i]) for i in range(self._size)) + ']'