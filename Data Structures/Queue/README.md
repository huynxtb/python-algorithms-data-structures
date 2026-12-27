# Queue

## Introduction
A Queue is a linear data structure that follows the First-In, First-Out (FIFO) principle. Elements are added at the 'rear' and removed from the 'front'. It is used in scenarios where order matters, such as task scheduling and handling requests in a system.

## Usage

q = Queue()
q.enqueue(1)
q.enqueue(2)
print(q.dequeue())  # Output: 1
print(q.peek())     # Output: 2
print(q.size())     # Output: 1
print(q.is_empty()) # Output: False


## Detailed Explanation
The `Queue` class uses a Python list to store elements. The `enqueue` method adds an item to the end of the list, while the `dequeue` method removes the first item from the list. The `peek` method allows viewing the first item without removing it. The `is_empty` method checks if the queue has any elements, and the `size` method returns the number of elements in the queue.

## Complexity Analysis
- **enqueue**: O(1) - Adding an element to the end of the list is constant time.
- **dequeue**: O(n) - Removing the first element requires shifting all other elements.
- **peek**: O(1) - Accessing the first element is constant time.
- **is_empty**: O(1) - Checking if the list is empty is constant time.
- **size**: O(1) - Getting the size of the list is constant time.