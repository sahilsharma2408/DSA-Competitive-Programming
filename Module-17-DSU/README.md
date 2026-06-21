# Module 17 — Disjoint Set Union (Union-Find)

**Phase:** Interview Depth | **Estimated Days:** 3

## Key Concepts
- Union-Find data structure
- Union by Rank (keep tree balanced)
- Path Compression (flatten tree on find)
- Together: near O(1) amortized per operation (inverse Ackermann)
- Applications: Kruskal's MST, connected components, redundant connections

## Time Complexity Table

| Operation | Naive | With Rank | With Rank+Path Compression |
|-----------|-------|-----------|---------------------------|
| Find | O(n) | O(log n) | O(α(n)) ≈ O(1) |
| Union | O(n) | O(log n) | O(α(n)) ≈ O(1) |
| n operations | O(n²) | O(n log n) | O(n α(n)) |

## LeetCode Problems
| # | Problem | Difficulty |
|---|---------|------------|
| 684 | Redundant Connection | Medium |
| 685 | Redundant Connection II | Hard |
| 323 | Number of Connected Components | Medium |
| 200 | Number of Islands | Medium |
| 721 | Accounts Merge | Medium |
| 1584 | Min Cost to Connect All Points | Medium |
| 547 | Number of Provinces | Medium |

## Resources
- 📹 William Fiset DSU: https://www.youtube.com/watch?v=RBSGKlAvoiM
- 📹 NeetCode Union-Find: https://www.youtube.com/watch?v=8f1XPm4WOUc

## Patterns to Know
```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n  # connected components

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False  # already connected
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1
        self.count -= 1
        return True
```
