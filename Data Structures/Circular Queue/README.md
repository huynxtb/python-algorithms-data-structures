# Circular Queue

## Introduction
A Circular Queue is a linear data structure that follows the FIFO (First In First Out) principle but connects the end of the queue back to the front, forming a circle. This structure is useful when you want to utilize the available space efficiently, especially in scenarios where the queue is frequently filled and emptied.

## Usage
Here is a simple example of how to use the Circular Queue:

cq = CircularQueue(5)  # Create a Circular Queue of size 5
cq.enqueue(1)  # Add element 1
cq.enqueue(2)  # Add element 2
print(cq.front_element())  # View front element (1)
print(cq.dequeue())  # Remove element (1)
print(cq.is_empty())  # Check if empty (False)


## Detailed Explanation
The Circular Queue implementation maintains an array of fixed size. It uses two pointers, `front` and `rear`, to track the positions of the first and last elements in the queue. When adding an element, the `rear` pointer is incremented in a circular manner using modulo operation. Similarly, when removing an element, the `front` pointer is incremented. This allows the queue to wrap around and utilize empty spaces efficiently.

## Complexity Analysis
- **Time Complexity:**
  - Enqueue: O(1)
  - Dequeue: O(1)
  - Front Element: O(1)
- **Space Complexity:** O(n) where n is the size of the queue.