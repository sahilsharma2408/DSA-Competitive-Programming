"""
Big-O Notation Examples & Analysis
Module 01 — Foundations

Time Complexity: see per-function docstrings
Space Complexity: see per-function docstrings
"""

from typing import List, Optional


# ─── O(1) — Constant Time ───────────────────────────────────────────────────

def get_first(arr: List[int]) -> Optional[int]:
    """
    Return the first element of a list.

    Time:  O(1)
    Space: O(1)
    """
    return arr[0] if arr else None


# ─── O(log n) — Logarithmic Time ────────────────────────────────────────────

def binary_search(arr: List[int], target: int) -> int:
    """
    Classic binary search on a sorted array.

    Time:  O(log n)
    Space: O(1) iterative

    Returns index of target or -1 if not found.
    """
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# ─── O(n) — Linear Time ─────────────────────────────────────────────────────

def linear_search(arr: List[int], target: int) -> int:
    """
    Scan every element.

    Time:  O(n)
    Space: O(1)
    """
    for i, v in enumerate(arr):
        if v == target:
            return i
    return -1


def find_max(arr: List[int]) -> int:
    """
    Find maximum value.

    Time:  O(n)
    Space: O(1)
    """
    if not arr:
        raise ValueError("Empty array")
    max_val = arr[0]
    for v in arr[1:]:
        if v > max_val:
            max_val = v
    return max_val


# ─── O(n log n) — Linearithmic ───────────────────────────────────────────────

def merge_sort(arr: List[int]) -> List[int]:
    """
    Merge sort — classic divide and conquer.

    Recurrence: T(n) = 2T(n/2) + O(n)  =>  O(n log n)
    Time:  O(n log n)
    Space: O(n)  (auxiliary arrays at each level)
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: List[int], right: List[int]) -> List[int]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ─── O(n²) — Quadratic Time ──────────────────────────────────────────────────

def bubble_sort(arr: List[int]) -> List[int]:
    """
    Bubble sort — educational, avoid in practice.

    Time:  O(n²)
    Space: O(1)
    """
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# ─── O(2ⁿ) — Exponential Time ────────────────────────────────────────────────

def fibonacci_naive(n: int) -> int:
    """
    Naive Fibonacci — exponential due to overlapping sub-problems.

    Time:  O(2ⁿ)  ← terrible, use memoization in practice
    Space: O(n)   call stack depth
    """
    if n <= 1:
        return n
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


def fibonacci_memo(n: int, memo: dict = None) -> int:
    """
    Fibonacci with memoization.

    Time:  O(n)
    Space: O(n)
    """
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


# ─── UMPIRE Demo: Two Sum ─────────────────────────────────────────────────────

def two_sum(nums: List[int], target: int) -> List[int]:
    """
    LeetCode 1 — Two Sum (UMPIRE walkthrough in comments).

    U: Given array of ints, find indices i,j s.t. nums[i]+nums[j]==target.
       Exactly one solution exists.
    M: Hash Map pattern — store complement lookups.
    P: For each num, check if (target - num) in seen. If yes return indices.
    I: See below.
    R: nums=[2,7,11,15], target=9 → seen={2:0} → 7 found complement 2 → [0,1] ✓
    E: Time O(n), Space O(n).

    Time:  O(n)
    Space: O(n)
    """
    seen: dict[int, int] = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []  # guaranteed to find a solution per problem statement


if __name__ == "__main__":
    # Quick smoke tests
    arr = [3, 1, 4, 1, 5, 9, 2, 6]
    assert binary_search(sorted(arr), 5) != -1
    assert merge_sort(arr) == sorted(arr)
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert fibonacci_memo(10) == 55
    print("All Module-01 checks passed.")
