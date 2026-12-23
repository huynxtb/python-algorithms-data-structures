from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def zigzagLevelOrder(root: TreeNode | None) -> list[list[int]]:
    """
    Performs a zigzag level order traversal of a binary tree.

    Args:
        root: The root node of the binary tree.

    Returns:
        A list of lists, where each inner list represents a level of the tree
        and contains node values in zigzag order (left-to-right, then right-to-left,
        alternating).
    """
    if not root:
        return []

    result = []
    queue = deque([root])
    left_to_right = True

    while queue:
        level_size = len(queue)
        current_level = []

        for _ in range(level_size):
            node = queue.popleft()

            if left_to_right:
                current_level.append(node.val)
            else:
                current_level.insert(0, node.val) # Insert at the beginning for right-to-left

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(current_level)
        left_to_right = not left_to_right # Toggle direction for the next level

    return result
