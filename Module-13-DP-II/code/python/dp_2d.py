"""
Dynamic Programming II — 2D DP, Knapsack, State Machine, Interval DP
Module 13 — DP II
"""

from typing import List


# ─── 2D Grid DP ──────────────────────────────────────────────────────────────

def unique_paths(m: int, n: int) -> int:
    """
    LeetCode 62 — Unique Paths.
    Robot moves only right or down in m×n grid.

    Time:  O(m × n)
    Space: O(n)

    >>> unique_paths(3, 7)
    28
    """
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]
    return dp[-1]


def min_path_sum(grid: List[List[int]]) -> int:
    """
    LeetCode 64 — Minimum Path Sum.

    Time:  O(m × n)
    Space: O(n)

    >>> min_path_sum([[1,3,1],[1,5,1],[4,2,1]])
    7
    """
    m, n = len(grid), len(grid[0])
    dp = grid[0][:]
    for j in range(1, n):
        dp[j] += dp[j-1]
    for i in range(1, m):
        dp[0] += grid[i][0]
        for j in range(1, n):
            dp[j] = grid[i][j] + min(dp[j], dp[j-1])
    return dp[-1]


# ─── 0/1 Knapsack ────────────────────────────────────────────────────────────

def knapsack_01(weights: List[int], values: List[int], W: int) -> int:
    """
    Classic 0/1 Knapsack.
    Each item used at most once.

    Time:  O(n × W)
    Space: O(W)

    >>> knapsack_01([1,3,4,5],[1,4,5,7], 7)
    9
    """
    dp = [0] * (W + 1)
    for i in range(len(weights)):
        for w in range(W, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[W]


def can_partition(nums: List[int]) -> bool:
    """
    LeetCode 416 — Partition Equal Subset Sum.
    Can array be split into two equal-sum subsets?
    Reduces to: can we find subset with sum = total/2?

    Time:  O(n × sum/2)
    Space: O(sum/2)

    >>> can_partition([1,5,11,5])
    True
    >>> can_partition([1,2,3,5])
    False
    """
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for t in range(target, num - 1, -1):
            dp[t] = dp[t] or dp[t - num]
    return dp[target]


# ─── State Machine DP ────────────────────────────────────────────────────────

def max_profit_two_transactions(prices: List[int]) -> int:
    """
    LeetCode 123 — Best Time to Buy and Sell Stock III.
    At most 2 transactions.

    States: buy1, sell1, buy2, sell2

    Time:  O(n)
    Space: O(1)

    >>> max_profit_two_transactions([3,3,5,0,0,3,1,4])
    6
    """
    buy1 = buy2 = float('-inf')
    sell1 = sell2 = 0
    for price in prices:
        buy1  = max(buy1,  -price)
        sell1 = max(sell1, buy1 + price)
        buy2  = max(buy2,  sell1 - price)
        sell2 = max(sell2, buy2 + price)
    return sell2


def max_profit_with_cooldown(prices: List[int]) -> int:
    """
    LeetCode 309 — Best Time to Buy and Sell Stock with Cooldown.
    After selling, must wait 1 day.

    States: hold (own stock), sold (just sold), rest (cooldown done)

    Time:  O(n)
    Space: O(1)

    >>> max_profit_with_cooldown([1,2,3,0,2])
    3
    """
    hold = -prices[0]
    sold = rest = 0
    for price in prices[1:]:
        hold, sold, rest = (
            max(hold, rest - price),
            hold + price,
            max(rest, sold)
        )
    return max(sold, rest)


# ─── Interval DP ─────────────────────────────────────────────────────────────

def longest_palindromic_substring(s: str) -> str:
    """
    LeetCode 5 — Longest Palindromic Substring.
    Expand around center approach (O(n) space avoided).

    Time:  O(n²)
    Space: O(1)

    >>> longest_palindromic_substring("babad")
    'bab'
    """
    best = s[0]
    for center in range(len(s)):
        # Odd length
        lo, hi = center, center
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            if hi - lo + 1 > len(best):
                best = s[lo:hi+1]
            lo -= 1; hi += 1
        # Even length
        lo, hi = center, center + 1
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            if hi - lo + 1 > len(best):
                best = s[lo:hi+1]
            lo -= 1; hi += 1
    return best


def longest_palindromic_subsequence(s: str) -> int:
    """
    LeetCode 516 — Longest Palindromic Subsequence.
    dp[i][j] = LPS of s[i..j]

    Time:  O(n²)
    Space: O(n²)

    >>> longest_palindromic_subsequence("bbbab")
    4
    """
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    return dp[0][n-1]


def burst_balloons(nums: List[int]) -> int:
    """
    LeetCode 312 — Burst Balloons (Hard).
    Add boundary 1s. dp[i][j] = max coins from bursting all balloons in (i,j).

    Time:  O(n³)
    Space: O(n²)

    >>> burst_balloons([3,1,5,8])
    167
    """
    nums = [1] + nums + [1]
    n = len(nums)
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for left in range(0, n - length):
            right = left + length
            for k in range(left + 1, right):
                dp[left][right] = max(
                    dp[left][right],
                    nums[left] * nums[k] * nums[right] + dp[left][k] + dp[k][right]
                )
    return dp[0][n-1]


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert unique_paths(3, 7) == 28
    assert can_partition([1,5,11,5]) == True
    assert max_profit_two_transactions([3,3,5,0,0,3,1,4]) == 6
    assert longest_palindromic_subsequence("bbbab") == 4
    assert burst_balloons([3,1,5,8]) == 167
    print("All dp_2d checks passed.")
