class SparseArray:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.data = {}
        self.size = 0

    def set(self, index, value):
        if index >= self.capacity:
            self._resize(index + 1)
        if index not in self.data:
            self.size += 1
        self.data[index] = value

    def get(self, index, default=0):
        return self.data.get(index, default)

    def remove(self, index):
        if index in self.data:
            del self.data[index]
            self.size -= 1
            if self.size < self.capacity // 4:
                self._resize(self.capacity // 2)

    def _resize(self, new_capacity):
        if new_capacity < 1:
            new_capacity = 1
        self.capacity = new_capacity
        # No need to actually resize the dictionary, but we could manage a list if needed.

    def current_size(self):
        return self.size