"""
Dynamic Programming I — 1D DP, LIS, String DP
Module 12 — DP I
"""

from typing import List
import bisect


# ─── 1D DP ───────────────────────────────────────────────────────────────────

def climb_stairs(n: int) -> int:
    """
    LeetCode 70 — Climbing Stairs.
    How many ways to reach step n (1 or 2 steps at a time).

    Time:  O(n)
    Space: O(1)

    >>> climb_stairs(5)
    8
    """
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


def house_robber(nums: List[int]) -> int:
    """
    LeetCode 198 — House Robber.
    Max money without robbing adjacent houses.

    Time:  O(n)
    Space: O(1)

    >>> house_robber([2,7,9,3,1])
    12
    """
    prev2 = prev1 = 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1


def house_robber_ii(nums: List[int]) -> int:
    """
    LeetCode 213 — House Robber II (circular street).
    Run house_robber twice: [0..n-2] and [1..n-1], take max.

    Time:  O(n)
    Space: O(1)

    >>> house_robber_ii([2,3,2])
    3
    """
    def rob_linear(houses: List[int]) -> int:
        prev2 = prev1 = 0
        for h in houses:
            prev2, prev1 = prev1, max(prev1, prev2 + h)
        return prev1

    if len(nums) == 1:
        return nums[0]
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))


def max_product_subarray(nums: List[int]) -> int:
    """
    LeetCode 152 — Maximum Product Subarray.
    Track both min and max at each step (negatives flip signs).

    Time:  O(n)
    Space: O(1)

    >>> max_product_subarray([2,3,-2,4])
    6
    """
    cur_max = cur_min = result = nums[0]
    for num in nums[1:]:
        candidates = (num, cur_max * num, cur_min * num)
        cur_max = max(candidates)
        cur_min = min(candidates)
        result = max(result, cur_max)
    return result


def word_break(s: str, word_dict: List[str]) -> bool:
    """
    LeetCode 139 — Word Break.
    Can string s be segmented into dictionary words?

    dp[i] = True if s[:i] can be segmented.

    Time:  O(n² × m)  m = avg word length
    Space: O(n)

    >>> word_break("leetcode", ["leet","code"])
    True
    >>> word_break("applepenapple", ["apple","pen"])
    True
    """
    word_set = set(word_dict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[n]


# ─── Longest Increasing Subsequence ──────────────────────────────────────────

def lis_dp(nums: List[int]) -> int:
    """
    LeetCode 300 — Longest Increasing Subsequence (O(n²) DP).

    dp[i] = length of LIS ending at index i.

    Time:  O(n²)
    Space: O(n)

    >>> lis_dp([10,9,2,5,3,7,101,18])
    4
    """
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


def lis_binary_search(nums: List[int]) -> int:
    """
    LIS using patience sorting / binary search.

    Maintain 'tails': tails[i] = smallest tail of IS of length i+1.
    Use bisect to find insertion point.

    Time:  O(n log n)
    Space: O(n)

    >>> lis_binary_search([10,9,2,5,3,7,101,18])
    4
    """
    tails: List[int] = []
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)


# ─── String DP ───────────────────────────────────────────────────────────────

def longest_common_subsequence(text1: str, text2: str) -> int:
    """
    LeetCode 1143 — Longest Common Subsequence.

    dp[i][j] = LCS of text1[:i] and text2[:j]

    Time:  O(m × n)
    Space: O(m × n)

    >>> longest_common_subsequence("abcde", "ace")
    3
    """
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]


def edit_distance(word1: str, word2: str) -> int:
    """
    LeetCode 72 — Edit Distance (Hard).
    Min operations (insert, delete, replace) to convert word1 to word2.

    dp[i][j] = edit distance of word1[:i] and word2[:j]

    Time:  O(m × n)
    Space: O(m × n)

    >>> edit_distance("horse", "ros")
    3
    """
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]


# ─── Coin Change (Unbounded Knapsack) ────────────────────────────────────────

def coin_change(coins: List[int], amount: int) -> int:
    """
    LeetCode 322 — Coin Change.
    Min coins to make amount. Return -1 if impossible.

    Time:  O(amount × n)
    Space: O(amount)

    >>> coin_change([1,5,11], 15)
    3
    >>> coin_change([2], 3)
    -1
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1


def coin_change_2(amount: int, coins: List[int]) -> int:
    """
    LeetCode 518 — Coin Change 2.
    Number of combinations to make amount.

    Time:  O(amount × n)
    Space: O(amount)

    >>> coin_change_2(5, [1,2,5])
    4
    """
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]
    return dp[amount]


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert lis_binary_search([10,9,2,5,3,7,101,18]) == 4
    assert edit_distance("horse", "ros") == 3
    assert coin_change([1,5,11], 15) == 3
    assert coin_change_2(5, [1,2,5]) == 4
    print("All dp_1d checks passed.")
