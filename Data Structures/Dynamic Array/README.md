# Dynamic Array

## Introduction
A Dynamic Array is a data structure that mimics the behavior of a list while allowing for low-level management of the underlying array. It is useful when you need a resizable array that can grow and shrink as needed, providing efficient access and modification of elements.

## Usage

# Example of using DynamicArray
array = DynamicArray()
array.append(1)
array.append(2)
array.append(3)
print(array)  # Output: [1, 2, 3]
print(array.get(1))  # Output: 2
array.remove()
print(array)  # Output: [1, 2]
print(array.size())  # Output: 2
print(array.capacity())  # Output: 4


## Detailed Explanation
The `DynamicArray` class starts with an initial capacity of 1. When elements are appended, if the current size equals the capacity, the array is resized to double its current capacity. The `remove` method decreases the size and checks if the array should shrink when it becomes less than a quarter full, ensuring it does not go below a capacity of 1. The `get` method retrieves elements at specified indices, returning `None` for out-of-bounds indices. The `size` and `capacity` methods return the current number of elements and the total capacity of the array, respectively. The `__str__` method provides a human-readable representation of the array.

## Complexity Analysis
- **Append Operation:** Average O(1), worst-case O(n) when resizing occurs.
- **Get Operation:** O(1)
- **Remove Operation:** Average O(1), worst-case O(n) when resizing occurs.
- **Space Complexity:** O(n) where n is the number of elements in the array.