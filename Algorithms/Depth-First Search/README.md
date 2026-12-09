# Depth-First Search

## Introduction
Depth-First Search (DFS) is an algorithm for traversing or searching tree or graph data structures. The algorithm starts at the root (or an arbitrary node in the case of a graph) and explores as far as possible along each branch before backtracking. It is useful for scenarios where you want to explore all possible paths in a graph or tree.

## Usage

# Create a graph instance
graph = Graph()
# Add edges
graph.add_edge(1, 2)
graph.add_edge(1, 3)
graph.add_edge(2, 4)
graph.add_edge(2, 5)
graph.add_edge(3, 6)
# Perform DFS
print("Recursive DFS:")
graph.dfs_recursive(1)
print("\nIterative DFS:")
graph.dfs_iterative(1)


## Detailed Explanation
The `Graph` class provides methods to add edges and perform DFS. The `add_edge` method creates an undirected edge between two nodes. The `dfs_recursive` method uses recursion to visit nodes, while `dfs_iterative` uses a stack to achieve the same result iteratively. Both methods maintain a set of visited nodes to avoid cycles and repeated visits.

## Complexity Analysis
- **Time Complexity:** O(V + E), where V is the number of vertices and E is the number of edges. Each vertex and edge is explored once.
- **Space Complexity:** O(V) for the visited set and the recursion stack in the recursive approach, and O(V) for the stack in the iterative approach.