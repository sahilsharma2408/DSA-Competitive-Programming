# Module 12 — Dynamic Programming I

**Phase:** Interview Depth | **Estimated Days:** 7

## Key Concepts
- Overlapping subproblems + optimal substructure = DP
- Top-down (memoization) vs Bottom-up (tabulation)
- 1D DP: Fibonacci, Climbing Stairs, House Robber
- Longest Increasing Subsequence (LIS) — O(n log n) with patience sorting
- String DP: Longest Common Subsequence, Edit Distance
- Coin Change, Unbounded Knapsack

## Time Complexity Table

| Problem | Time | Space |
|---------|------|-------|
| Fibonacci (DP) | O(n) | O(n) or O(1) |
| Climbing Stairs | O(n) | O(1) |
| House Robber | O(n) | O(1) |
| LIS (DP) | O(n²) | O(n) |
| LIS (binary search) | O(n log n) | O(n) |
| LCS | O(m × n) | O(m × n) |
| Edit Distance | O(m × n) | O(m × n) |
| Coin Change | O(amount × n) | O(amount) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 70 | Climbing Stairs | Easy | 1D DP |
| 198 | House Robber | Medium | 1D DP |
| 213 | House Robber II | Medium | 1D DP |
| 300 | Longest Increasing Subsequence | Medium | LIS |
| 1143 | Longest Common Subsequence | Medium | String DP |
| 72 | Edit Distance | Hard | String DP |
| 322 | Coin Change | Medium | Unbounded Knapsack |
| 518 | Coin Change 2 | Medium | Unbounded Knapsack |
| 152 | Maximum Product Subarray | Medium | 1D DP |
| 139 | Word Break | Medium | 1D DP |

## Resources
- 📹 Striver DP Intro: https://www.youtube.com/watch?v=tyB0ztf0DNY
- 📹 NeetCode DP Playlist: https://www.youtube.com/watch?v=73r3KWiW5Cg

## Patterns to Know
```python
# 1D DP template (rolling variables)
prev2, prev1 = base_cases
for i in range(2, n+1):
    curr = f(prev1, prev2)
    prev2, prev1 = prev1, curr

# LCS pattern
dp = [[0]*(m+1) for _ in range(n+1)]
for i in range(1, n+1):
    for j in range(1, m+1):
        if text1[i-1] == text2[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])
```
