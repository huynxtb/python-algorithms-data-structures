# Skip Graph

## Introduction
A Skip Graph is a probabilistic data structure that allows for efficient search, insertion, and deletion operations. It is similar to a Skip List but has a layered structure that enables faster traversal. Skip Graphs are particularly useful in scenarios where dynamic data needs to be managed efficiently, such as in distributed systems or databases.

## Usage

skip_graph = SkipGraph()
skip_graph.insert(10)
skip_graph.insert(20)
skip_graph.insert(30)
print(skip_graph.search(20))  # Output: True
skip_graph.delete(20)
print(skip_graph.search(20))  # Output: False


## Detailed Explanation
The Skip Graph consists of nodes that hold values and pointers to other nodes at various levels. Each node can point to multiple nodes at higher levels, allowing for faster traversal. The `insert` method adds a new value by determining the appropriate level for the new node and updating the forward pointers accordingly. The `search` method traverses the graph to find a specific value, while the `delete` method removes a value and updates the pointers to maintain the structure.

## Complexity Analysis
- **Insertion:** O(log n) on average, O(n) in the worst case.
- **Search:** O(log n) on average, O(n) in the worst case.
- **Deletion:** O(log n) on average, O(n) in the worst case.
- **Space Complexity:** O(n) for storing the nodes.