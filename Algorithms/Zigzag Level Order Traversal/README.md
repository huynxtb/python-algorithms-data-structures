# Zigzag Level Order Traversal

## Introduction

The Zigzag Level Order Traversal algorithm visits the nodes of a binary tree level by level, but with an alternating direction for each level. The first level is traversed from left to right, the second from right to left, the third from left to right, and so on. This is useful when you need to process tree nodes in a specific, non-standard level-by-level order.

## Usage


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def zigzagLevelOrder(root: TreeNode | None) -> list[list[int]]:
    # ... (implementation as provided in the code section) ...
    pass

# Example Usage:
# Construct a sample binary tree:
#       3
#      / \
#     9  20
#       /  \
#      15   7

root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

# Perform zigzag level order traversal
traversal_result = zigzagLevelOrder(root)

# Print the result
print(traversal_result)
# Expected Output: [[3], [20, 9], [15, 7]]


## Detailed Explanation

The implementation uses a Breadth-First Search (BFS) approach with a `deque` (double-ended queue) for efficient additions and removals from both ends. A boolean flag, `left_to_right`, keeps track of the current traversal direction.

1.  **Initialization**: 
    *   An empty list `result` is created to store the final zigzag traversal.
    *   A `deque` named `queue` is initialized with the `root` node.
    *   A boolean variable `left_to_right` is set to `True`, indicating the first level should be traversed from left to right.

2.  **Level-by-Level Traversal**: 
    *   The `while queue:` loop continues as long as there are nodes to process.
    *   Inside the loop, `level_size` stores the number of nodes at the current level.
    *   `current_level` is a list to store the values of nodes at the current level.

3.  **Processing Nodes within a Level**: 
    *   A `for` loop iterates `level_size` times to process all nodes at the current level.
    *   `node = queue.popleft()` dequeues a node.
    *   **Zigzag Logic**: 
        *   If `left_to_right` is `True`, the node's value is appended to `current_level` (left-to-right).
        *   If `left_to_right` is `False`, the node's value is inserted at the beginning of `current_level` using `current_level.insert(0, node.val)` (right-to-left).
    *   The left and right children of the current `node` are enqueued for the next level's processing.

4.  **Updating Direction**: 
    *   After processing all nodes at a level, `result.append(current_level)` adds the collected level values to the final result.
    *   `left_to_right = not left_to_right` toggles the direction for the next level.

5.  **Return**: 
    *   Once the queue is empty, the `result` list containing the zigzag level order traversal is returned.

## Complexity Analysis

*   **Time Complexity**: O(N), where N is the number of nodes in the binary tree. Each node is visited and processed exactly once.
*   **Space Complexity**: O(W), where W is the maximum width of the binary tree. In the worst case (a complete binary tree), the queue can hold up to N/2 nodes at the widest level. Therefore, the space complexity can also be considered O(N) in the worst case.