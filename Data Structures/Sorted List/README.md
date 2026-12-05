# Sorted List

## Introduction
The `SortedList` data structure maintains a list of unique elements in sorted order. It is useful when you need to frequently insert, delete, or check for the existence of elements while keeping them sorted. This structure is particularly beneficial in scenarios where order matters and duplicates are not allowed.

## Usage
Here is a simple example of how to use the `SortedList`:


sorted_list = SortedList()

# Insert elements
sorted_list.insert(5)
sorted_list.insert(3)
sorted_list.insert(8)

# Check if an element exists
print(sorted_list.contains(3))  # Output: True
print(sorted_list.contains(4))  # Output: False

# Get all elements
print(sorted_list.get_all())  # Output: [3, 5, 8]

# Delete an element
sorted_list.delete(3)
print(sorted_list.get_all())  # Output: [5, 8]


## Detailed Explanation
The `SortedList` class uses a list to store elements and maintains its sorted order through binary search for insertion and deletion. The `insert` method checks if the value already exists and, if not, finds the correct index to insert it using binary search. The `delete` method also uses binary search to find the index of the value to be removed. The `contains` method checks for the existence of a value using binary search, and `get_all` simply returns the stored elements in sorted order.

## Complexity Analysis
- **Insertion:** O(n) in the worst case due to the list's insert operation, but O(log n) for finding the insertion point.
- **Deletion:** O(n) in the worst case due to the list's delete operation, but O(log n) for finding the deletion point.
- **Contains:** O(log n) due to binary search.
- **Get All:** O(n) to return the list of elements.

The space complexity is O(n) where n is the number of elements in the list.