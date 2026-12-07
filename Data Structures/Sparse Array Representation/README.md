# Sparse Array Representation

## Introduction
The Sparse Array Representation is a data structure designed to efficiently store and manage large arrays that contain a significant number of zeros or default values. This implementation allows for dynamic resizing and provides methods to set, get, and remove values at specific indices, making it suitable for scenarios where memory efficiency is crucial.

## Usage

sparse_array = SparseArray()
sparse_array.set(5, 10)
print(sparse_array.get(5))  # Output: 10
print(sparse_array.get(1))  # Output: 0 (default value)
sparse_array.remove(5)
print(sparse_array.get(5))  # Output: 0 (default value)
print(sparse_array.current_size())  # Output: 0


## Detailed Explanation
The `SparseArray` class initializes with a specified capacity and uses a dictionary to store non-zero values. The `set` method allows adding values at specific indices, resizing the array if necessary. The `get` method retrieves values, returning a default if the index is not set. The `remove` method deletes values and resizes the array if the number of non-zero entries falls below a quarter of the capacity. The `current_size` method returns the count of non-zero entries.

## Complexity Analysis
- **Set Operation:** Average O(1) time complexity, O(n) space complexity in the worst case when resizing.
- **Get Operation:** O(1) time complexity, O(1) space complexity.
- **Remove Operation:** Average O(1) time complexity, O(n) space complexity in the worst case when resizing.
- **Current Size Operation:** O(1) time complexity, O(1) space complexity.