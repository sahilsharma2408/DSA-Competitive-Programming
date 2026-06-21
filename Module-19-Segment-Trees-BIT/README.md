# Module 19 — Segment Trees & Binary Indexed Trees

**Phase:** Competitive Programming | **Estimated Days:** 5

## Key Concepts
- Segment Tree: range queries + point updates in O(log n)
- Lazy Propagation: range updates in O(log n)
- Fenwick Tree (BIT): prefix sums with updates in O(log n)
- Coordinate Compression with BIT
- Merge Sort Tree (offline queries)

## Time Complexity Table

| Operation | Segment Tree | BIT (Fenwick) |
|-----------|-------------|---------------|
| Build | O(n) | O(n log n) |
| Point Update | O(log n) | O(log n) |
| Range Query | O(log n) | O(log n) |
| Range Update + Range Query | O(log n) w/ lazy | O(log n) w/ 2 BITs |

## LeetCode / Competitive Problems
| Problem | Source | Difficulty |
|---------|--------|------------|
| 307 — Range Sum Query Mutable | LeetCode | Medium |
| 315 — Count Smaller Numbers | LeetCode | Hard |
| 327 — Count of Range Sum | LeetCode | Hard |
| CSES — Range Sum Queries II | CSES | Medium |
| CSES — Range Minimum Queries | CSES | Medium |

## Resources
- 📹 William Fiset Segment Tree: https://www.youtube.com/watch?v=xztU7lmDLv8
- 📹 BIT Tutorial: https://www.youtube.com/watch?v=kPaJfAUwViY

## Patterns to Know
```python
# BIT (1-indexed): prefix sum queries
class BIT:
    def __init__(self, n): self.tree = [0]*(n+1)
    def update(self, i, delta):
        while i < len(self.tree): self.tree[i] += delta; i += i & (-i)
    def query(self, i):
        s = 0
        while i > 0: s += self.tree[i]; i -= i & (-i)
        return s
    def range_query(self, l, r): return self.query(r) - self.query(l-1)
```
