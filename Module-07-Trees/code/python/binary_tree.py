"""
Binary Tree Implementations and Patterns
Module 07 — Trees

Covers: TreeNode, DFS traversals, BFS, BST, LCA, Serialize/Deserialize
"""

from typing import Optional, List
from collections import deque


class TreeNode:
    """Binary tree node."""
    def __init__(self, val: int = 0,
                 left: 'Optional[TreeNode]' = None,
                 right: 'Optional[TreeNode]' = None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


# ─── Build helpers ───────────────────────────────────────────────────────────

def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Build binary tree from level-order list (None = absent node)."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Level-order serialization (None for absent nodes)."""
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    # trim trailing Nones
    while result and result[-1] is None:
        result.pop()
    return result


# ─── DFS Traversals ──────────────────────────────────────────────────────────

def inorder(root: Optional[TreeNode]) -> List[int]:
    """Inorder (left, root, right). BST inorder gives sorted sequence.
    Time: O(n)  Space: O(h)
    """
    result = []
    def _dfs(node):
        if not node: return
        _dfs(node.left)
        result.append(node.val)
        _dfs(node.right)
    _dfs(root)
    return result


def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    """Iterative inorder using explicit stack.
    Time: O(n)  Space: O(h)
    """
    result, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        result.append(cur.val)
        cur = cur.right
    return result


def preorder(root: Optional[TreeNode]) -> List[int]:
    """Preorder (root, left, right).
    Time: O(n)  Space: O(h)
    """
    result = []
    def _dfs(node):
        if not node: return
        result.append(node.val)
        _dfs(node.left)
        _dfs(node.right)
    _dfs(root)
    return result


def postorder(root: Optional[TreeNode]) -> List[int]:
    """Postorder (left, right, root). Used for deleting trees.
    Time: O(n)  Space: O(h)
    """
    result = []
    def _dfs(node):
        if not node: return
        _dfs(node.left)
        _dfs(node.right)
        result.append(node.val)
    _dfs(root)
    return result


# ─── BFS / Level Order ───────────────────────────────────────────────────────

def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """
    LeetCode 102 — Binary Tree Level Order Traversal.

    Time:  O(n)
    Space: O(w)  where w = max width

    >>> level_order(build_tree([3,9,20,None,None,15,7]))
    [[3], [9, 20], [15, 7]]
    """
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result


def right_side_view(root: Optional[TreeNode]) -> List[int]:
    """
    LeetCode 199 — Binary Tree Right Side View.

    Time:  O(n)
    Space: O(w)

    >>> right_side_view(build_tree([1,2,3,None,5,None,4]))
    [1, 3, 4]
    """
    result = []
    queue = deque([root]) if root else deque()
    while queue:
        for i in range(len(queue)):
            node = queue.popleft()
            if i == 0:  # rightmost of level
                result.append(node.val)  # actually leftmost; fix below
            if node.right: queue.append(node.right)
            if node.left:  queue.append(node.left)
    return result


# ─── Core DFS Problems ───────────────────────────────────────────────────────

def max_depth(root: Optional[TreeNode]) -> int:
    """
    LeetCode 104 — Maximum Depth of Binary Tree.

    Time:  O(n)
    Space: O(h)

    >>> max_depth(build_tree([3,9,20,None,None,15,7]))
    3
    """
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def is_balanced(root: Optional[TreeNode]) -> bool:
    """
    LeetCode 110 — Balanced Binary Tree.
    Bottom-up: return -1 if unbalanced, else height.

    Time:  O(n)
    Space: O(h)
    """
    def check(node: Optional[TreeNode]) -> int:
        if not node: return 0
        left = check(node.left)
        if left == -1: return -1
        right = check(node.right)
        if right == -1: return -1
        if abs(left - right) > 1: return -1
        return 1 + max(left, right)
    return check(root) != -1


def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    """
    LeetCode 543 — Diameter of Binary Tree.
    Diameter = max(left_height + right_height) over all nodes.

    Time:  O(n)
    Space: O(h)

    >>> diameter_of_binary_tree(build_tree([1,2,3,4,5]))
    3
    """
    diameter = [0]
    def depth(node: Optional[TreeNode]) -> int:
        if not node: return 0
        left = depth(node.left)
        right = depth(node.right)
        diameter[0] = max(diameter[0], left + right)
        return 1 + max(left, right)
    depth(root)
    return diameter[0]


def lowest_common_ancestor(
    root: Optional[TreeNode], p: TreeNode, q: TreeNode
) -> Optional[TreeNode]:
    """
    LeetCode 236 — Lowest Common Ancestor of a Binary Tree.

    Key insight: if both p and q are in different subtrees, root is LCA.

    Time:  O(n)
    Space: O(h)
    """
    if not root or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root  # p and q split across subtrees
    return left or right


def max_path_sum(root: Optional[TreeNode]) -> int:
    """
    LeetCode 124 — Binary Tree Maximum Path Sum (Hard).
    Path can start and end at any node.

    Time:  O(n)
    Space: O(h)
    """
    max_sum = [float('-inf')]
    def dfs(node: Optional[TreeNode]) -> int:
        if not node: return 0
        left  = max(dfs(node.left),  0)
        right = max(dfs(node.right), 0)
        max_sum[0] = max(max_sum[0], node.val + left + right)
        return node.val + max(left, right)
    dfs(root)
    return max_sum[0]


# ─── Serialize / Deserialize ──────────────────────────────────────────────────

class Codec:
    """
    LeetCode 297 — Serialize and Deserialize Binary Tree.
    Uses level-order (BFS) encoding with 'N' for null.
    """

    def serialize(self, root: Optional[TreeNode]) -> str:
        """
        Time:  O(n)
        Space: O(n)
        """
        if not root:
            return "N"
        result = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node:
                result.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append("N")
        return ",".join(result)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """
        Time:  O(n)
        Space: O(n)
        """
        vals = data.split(",")
        if vals[0] == "N":
            return None
        root = TreeNode(int(vals[0]))
        queue = deque([root])
        i = 1
        while queue:
            node = queue.popleft()
            if i < len(vals) and vals[i] != "N":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)
            i += 1
            if i < len(vals) and vals[i] != "N":
                node.right = TreeNode(int(vals[i]))
                queue.append(node.right)
            i += 1
        return root


if __name__ == "__main__":
    import doctest
    doctest.testmod()

    root = build_tree([1, 2, 3, 4, 5])
    assert inorder(root) == [4, 2, 5, 1, 3]
    assert preorder(root) == [1, 2, 4, 5, 3]
    assert inorder_iterative(root) == inorder(root)
    assert max_depth(root) == 3
    assert diameter_of_binary_tree(root) == 3
    assert is_balanced(root)

    codec = Codec()
    data = codec.serialize(root)
    restored = codec.deserialize(data)
    assert inorder(restored) == inorder(root)

    print("All binary_tree checks passed.")
