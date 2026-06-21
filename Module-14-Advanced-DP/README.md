# Module 14 — Advanced DP

**Phase:** Competitive Programming | **Estimated Days:** 5

## Key Concepts
- Bitmask DP (subset enumeration, TSP)
- Tree DP (rerooting technique)
- Digit DP (count numbers with digit constraints)
- Profile DP (broken profile)
- SOS DP (Sum over Subsets)

## Time Complexity Table

| Technique | Time | Space |
|-----------|------|-------|
| Bitmask DP | O(2ⁿ × n) | O(2ⁿ × n) |
| SOS DP | O(n × 2ⁿ) | O(2ⁿ) |
| Tree DP | O(n) | O(n) |
| Digit DP | O(digits × states) | O(same) |

## LeetCode / CF Problems
| Problem | Source | Difficulty |
|---------|--------|------------|
| 847 — Shortest Path Visiting All Nodes | LeetCode | Hard |
| 943 — Find Shortest Superstring | LeetCode | Hard |
| 1494 — Parallel Courses II | LeetCode | Hard |
| House Robber on Tree | LeetCode 337 | Medium |
| Digit DP template | CF | Variable |

## Resources
- 📹 Bitmask DP: https://www.youtube.com/watch?v=mBk4I0X46oI
- 📹 Digit DP: https://www.youtube.com/watch?v=gxyOfMSMnI4

## Patterns to Know
```python
# Bitmask DP: enumerate subsets
for mask in range(1 << n):
    for i in range(n):
        if mask & (1 << i):  # i is in mask
            prev_mask = mask ^ (1 << i)  # remove i

# SOS DP
dp = [f(i) for i in range(1 << n)]  # initialize
for i in range(n):
    for mask in range(1 << n):
        if mask & (1 << i):
            dp[mask] += dp[mask ^ (1 << i)]
```
