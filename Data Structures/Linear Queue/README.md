# Linear Queue

## Introduction
A Linear Queue is a data structure that follows the First In First Out (FIFO) principle. It is used to store a collection of elements in a sequential manner, where elements are added at the rear and removed from the front. This structure is useful in scenarios such as scheduling tasks, managing requests in a server, and handling asynchronous data.

## Usage

queue = LinearQueue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue.dequeue())  # Output: 1
print(queue.peek())     # Output: 2
print(queue.size())     # Output: 2
print(queue.is_empty()) # Output: False


## Detailed Explanation
The `LinearQueue` class uses a Python list to store its elements. The `enqueue` method appends an item to the end of the list, while the `dequeue` method removes the first item from the list, ensuring the FIFO order. The `peek` method allows checking the front item without removing it. The `is_empty` method checks if the queue has any elements, and the `size` method returns the current number of elements in the queue.

## Complexity Analysis
- **Enqueue:** O(1) - Adding an item to the end of the list is efficient.
- **Dequeue:** O(n) - Removing the first item requires shifting all other elements.
- **Peek:** O(1) - Accessing the first element is efficient.
- **Is Empty:** O(1) - Checking if the list is empty is efficient.
- **Size:** O(1) - Getting the size of the list is efficient.