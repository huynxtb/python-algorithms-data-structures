class SortedList:
    def __init__(self):
        self.data = []

    def insert(self, value):
        if value in self.data:
            return
        # Binary search for the correct insertion point
        left, right = 0, len(self.data)
        while left < right:
            mid = (left + right) // 2
            if self.data[mid] < value:
                left = mid + 1
            else:
                right = mid
        self.data.insert(left, value)

    def delete(self, value):
        if value not in self.data:
            return
        # Binary search to find the index of the value
        left, right = 0, len(self.data)
        while left < right:
            mid = (left + right) // 2
            if self.data[mid] < value:
                left = mid + 1
            else:
                right = mid
        # Remove the value
        del self.data[left]

    def contains(self, value):
        left, right = 0, len(self.data)
        while left < right:
            mid = (left + right) // 2
            if self.data[mid] < value:
                left = mid + 1
            else:
                right = mid
        return left < len(self.data) and self.data[left] == value

    def get_all(self):
        return self.data