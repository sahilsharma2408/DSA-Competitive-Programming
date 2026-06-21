# Module 07 — Trees

**Phase:** Interview Depth | **Estimated Days:** 6

## Key Concepts
- Binary Tree traversals: Inorder, Preorder, Postorder (iterative + recursive)
- Level-order traversal (BFS)
- Binary Search Tree (BST) operations
- Tree height, diameter, lowest common ancestor (LCA)
- Serialize/Deserialize binary tree
- Trie (covered in Module-15)

## Time Complexity Table

| Operation | BST (avg) | BST (worst) | Balanced BST |
|-----------|-----------|-------------|--------------|
| Search | O(log n) | O(n) | O(log n) |
| Insert | O(log n) | O(n) | O(log n) |
| Delete | O(log n) | O(n) | O(log n) |
| Traversal | O(n) | O(n) | O(n) |
| Height | O(n) | O(n) | O(log n) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 104 | Maximum Depth of Binary Tree | Easy | DFS |
| 226 | Invert Binary Tree | Easy | DFS |
| 100 | Same Tree | Easy | DFS |
| 572 | Subtree of Another Tree | Easy | DFS |
| 543 | Diameter of Binary Tree | Easy | DFS |
| 110 | Balanced Binary Tree | Easy | DFS |
| 102 | Binary Tree Level Order Traversal | Medium | BFS |
| 199 | Binary Tree Right Side View | Medium | BFS |
| 235 | LCA of BST | Medium | BST |
| 236 | LCA of Binary Tree | Medium | DFS |
| 105 | Construct from Preorder+Inorder | Medium | DFS |
| 297 | Serialize and Deserialize BT | Hard | BFS/DFS |
| 124 | Binary Tree Maximum Path Sum | Hard | DFS |

## Resources
- 📹 Striver Tree Traversals: https://www.youtube.com/watch?v=jmy0LaGET1I
- 📹 NeetCode Trees: https://www.youtube.com/watch?v=3nKR-j4XiGk

## Patterns to Know
```python
# DFS post-order (bottom-up information gathering)
def dfs(node):
    if not node: return base_case
    left = dfs(node.left)
    right = dfs(node.right)
    return combine(left, right, node.val)

# BFS level order
from collections import deque
def bfs(root):
    if not root: return []
    q = deque([root])
    while q:
        level_size = len(q)
        for _ in range(level_size):
            node = q.popleft()
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
```
