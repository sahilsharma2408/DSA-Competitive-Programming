# Module 13 — Dynamic Programming II

**Phase:** Interview Depth | **Estimated Days:** 6

## Key Concepts
- 2D DP (grid problems)
- 0/1 Knapsack
- State machine DP (stock problems)
- Interval DP (Burst Balloons, Matrix Chain)
- Palindrome DP

## Time Complexity Table

| Problem | Time | Space |
|---------|------|-------|
| Unique Paths | O(m × n) | O(m × n) → O(n) |
| 0/1 Knapsack | O(n × W) | O(W) |
| Best Time to Buy/Sell Stock III | O(n) | O(1) |
| Burst Balloons | O(n³) | O(n²) |
| Longest Palindromic Substring | O(n²) | O(n²) |
| Longest Palindromic Subsequence | O(n²) | O(n²) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 62 | Unique Paths | Medium | 2D DP |
| 63 | Unique Paths II | Medium | 2D DP |
| 64 | Minimum Path Sum | Medium | 2D DP |
| 416 | Partition Equal Subset Sum | Medium | 0/1 Knapsack |
| 494 | Target Sum | Medium | 0/1 Knapsack |
| 123 | Best Time to Buy Stock III | Hard | State Machine |
| 188 | Best Time to Buy Stock IV | Hard | State Machine |
| 312 | Burst Balloons | Hard | Interval DP |
| 5 | Longest Palindromic Substring | Medium | Interval DP |
| 516 | Longest Palindromic Subsequence | Medium | Interval DP |

## Resources
- 📹 NeetCode Knapsack: https://www.youtube.com/watch?v=Mjy4hd2xgrs
- 📹 Striver DP Part 2: https://www.youtube.com/watch?v=LfKeJeKosJA

## Patterns to Know
```python
# 0/1 Knapsack (iterate weights in reverse to avoid reuse)
dp = [0] * (W + 1)
for item in items:
    for w in range(W, item.weight - 1, -1):
        dp[w] = max(dp[w], dp[w - item.weight] + item.value)

# State Machine (stock with cooldown)
# States: hold, sold, rest
hold = -prices[0]
sold = rest = 0
for p in prices[1:]:
    hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
```
