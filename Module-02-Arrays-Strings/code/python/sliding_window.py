"""
Sliding Window Patterns
Module 02 — Arrays & Strings

Two flavors:
  1. Fixed-size window  — window size k is given
  2. Variable-size window — expand/shrink to satisfy a condition
"""

from typing import List
from collections import defaultdict


# ─── Fixed-Size Window ───────────────────────────────────────────────────────

def max_sum_subarray_k(nums: List[int], k: int) -> int:
    """
    Maximum sum of any contiguous subarray of size k.

    Time:  O(n)
    Space: O(1)

    >>> max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3)
    9
    """
    window_sum = sum(nums[:k])
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        best = max(best, window_sum)
    return best


def find_all_anagrams(s: str, p: str) -> List[int]:
    """
    LeetCode 438 — Find All Anagrams in a String.
    Fixed window of size len(p).

    Time:  O(n)
    Space: O(1)  (at most 26 chars)

    >>> find_all_anagrams("cbaebabacd", "abc")
    [0, 6]
    """
    from collections import Counter
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []

    for i in range(len(p), len(s)):
        # add right char
        window[s[i]] += 1
        # remove left char
        left = s[i - len(p)]
        window[left] -= 1
        if window[left] == 0:
            del window[left]
        if window == need:
            result.append(i - len(p) + 1)
    return result


# ─── Variable-Size Window ────────────────────────────────────────────────────

def length_of_longest_substring(s: str) -> int:
    """
    LeetCode 3 — Longest Substring Without Repeating Characters.

    Time:  O(n)
    Space: O(min(m, n)) where m = charset size

    >>> length_of_longest_substring("abcabcbb")
    3
    >>> length_of_longest_substring("bbbbb")
    1
    """
    char_index: dict[str, int] = {}
    best = left = 0
    for right, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= left:
            left = char_index[ch] + 1
        char_index[ch] = right
        best = max(best, right - left + 1)
    return best


def min_size_subarray_sum(target: int, nums: List[int]) -> int:
    """
    LeetCode 209 — Minimum Size Subarray Sum.
    Smallest contiguous subarray with sum >= target.

    Time:  O(n)
    Space: O(1)

    >>> min_size_subarray_sum(7, [2, 3, 1, 2, 4, 3])
    2
    """
    left = window_sum = 0
    best = float('inf')
    for right in range(len(nums)):
        window_sum += nums[right]
        while window_sum >= target:
            best = min(best, right - left + 1)
            window_sum -= nums[left]
            left += 1
    return 0 if best == float('inf') else best


def character_replacement(s: str, k: int) -> int:
    """
    LeetCode 424 — Longest Repeating Character Replacement.
    Can replace at most k chars; find longest valid window.

    Key insight: window is valid if (window_len - max_freq) <= k

    Time:  O(n)
    Space: O(1)

    >>> character_replacement("AABABBA", 1)
    4
    """
    count: dict[str, int] = defaultdict(int)
    max_freq = left = best = 0
    for right, ch in enumerate(s):
        count[ch] += 1
        max_freq = max(max_freq, count[ch])
        window_len = right - left + 1
        if window_len - max_freq > k:
            count[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


def min_window_substring(s: str, t: str) -> str:
    """
    LeetCode 76 — Minimum Window Substring (Hard).
    Smallest window in s containing all chars of t.

    Time:  O(n + m)
    Space: O(m)  where m = len(t)

    >>> min_window_substring("ADOBECODEBANC", "ABC")
    'BANC'
    """
    if not t or not s:
        return ""
    need = defaultdict(int)
    for ch in t:
        need[ch] += 1
    have, required = 0, len(need)
    window: dict[str, int] = defaultdict(int)
    best = (float('inf'), 0, 0)  # (length, left, right)
    left = 0

    for right, ch in enumerate(s):
        window[ch] += 1
        if ch in need and window[ch] == need[ch]:
            have += 1
        while have == required:
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right)
            window[s[left]] -= 1
            if s[left] in need and window[s[left]] < need[s[left]]:
                have -= 1
            left += 1

    return "" if best[0] == float('inf') else s[best[1]: best[2] + 1]


# ─── Prefix Sums ────────────────────────────────────────────────────────────

def build_prefix_sum(nums: List[int]) -> List[int]:
    """
    Build prefix sum array where prefix[i] = sum(nums[0..i-1]).
    prefix[0] = 0 (sentinel).

    Time:  O(n)
    Space: O(n)

    >>> build_prefix_sum([1, 2, 3, 4, 5])
    [0, 1, 3, 6, 10, 15]
    """
    prefix = [0] * (len(nums) + 1)
    for i, v in enumerate(nums):
        prefix[i + 1] = prefix[i] + v
    return prefix


def range_sum_query(prefix: List[int], l: int, r: int) -> int:
    """
    O(1) range sum query using prefix sum array.
    Returns sum of nums[l..r] (inclusive, 0-indexed).

    Time:  O(1)
    Space: O(1)
    """
    return prefix[r + 1] - prefix[l]


def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    """
    LeetCode 560 — Subarray Sum Equals K.
    Count subarrays with sum == k.

    Insight: prefix[j] - prefix[i] == k  =>  prefix[i] == prefix[j] - k

    Time:  O(n)
    Space: O(n)

    >>> subarray_sum_equals_k([1, 1, 1], 2)
    2
    """
    count_map: dict[int, int] = defaultdict(int)
    count_map[0] = 1
    running_sum = count = 0
    for num in nums:
        running_sum += num
        count += count_map[running_sum - k]
        count_map[running_sum] += 1
    return count


def product_except_self(nums: List[int]) -> List[int]:
    """
    LeetCode 238 — Product of Array Except Self.
    No division, O(n) time.

    Time:  O(n)
    Space: O(1)  (output array excluded)

    >>> product_except_self([1, 2, 3, 4])
    [24, 12, 8, 6]
    """
    n = len(nums)
    result = [1] * n
    # Left pass: result[i] = product of all elements to the left
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]
    # Right pass: multiply by product of all elements to the right
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


def max_subarray_kadane(nums: List[int]) -> int:
    """
    LeetCode 53 — Maximum Subarray (Kadane's Algorithm).

    Time:  O(n)
    Space: O(1)

    >>> max_subarray_kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    6
    """
    max_sum = cur_sum = nums[0]
    for num in nums[1:]:
        cur_sum = max(num, cur_sum + num)
        max_sum = max(max_sum, cur_sum)
    return max_sum


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert subarray_sum_equals_k([1,1,1], 2) == 2
    assert product_except_self([1,2,3,4]) == [24,12,8,6]
    assert max_subarray_kadane([-2,1,-3,4,-1,2,1,-5,4]) == 6
    print("All sliding_window/prefix_sum checks passed.")
