# Module 10 — Backtracking

**Phase:** Interview Depth | **Estimated Days:** 4

## Key Concepts
- Backtracking framework (choose, explore, un-choose)
- Subsets / Power Set
- Permutations (with and without duplicates)
- Combinations
- N-Queens
- Sudoku Solver
- Word Search

## Time Complexity Table

| Problem | Time | Space |
|---------|------|-------|
| Subsets | O(n × 2ⁿ) | O(n) |
| Permutations | O(n × n!) | O(n) |
| Combinations (n choose k) | O(k × C(n,k)) | O(k) |
| N-Queens | O(n!) | O(n) |
| Word Search | O(m × n × 4^L) | O(L) |

## LeetCode Problems
| # | Problem | Difficulty |
|---|---------|------------|
| 78 | Subsets | Medium |
| 90 | Subsets II (duplicates) | Medium |
| 46 | Permutations | Medium |
| 47 | Permutations II (duplicates) | Medium |
| 77 | Combinations | Medium |
| 39 | Combination Sum | Medium |
| 40 | Combination Sum II | Medium |
| 51 | N-Queens | Hard |
| 79 | Word Search | Medium |
| 131 | Palindrome Partitioning | Medium |

## Resources
- 📹 NeetCode Backtracking: https://www.youtube.com/watch?v=REOH22Xwdkk
- 📹 Striver Backtracking: https://www.youtube.com/watch?v=B7xOjYDTZYo

## Patterns to Know
```python
# Universal backtracking template
def backtrack(start, path, result):
    if is_complete(path):
        result.append(path[:])
        return
    for choice in get_choices(start):
        if is_valid(choice):
            path.append(choice)       # choose
            backtrack(next_start, path, result)  # explore
            path.pop()               # un-choose
```
