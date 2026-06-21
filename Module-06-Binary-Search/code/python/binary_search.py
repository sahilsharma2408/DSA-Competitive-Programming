"""
Binary Search Patterns
Module 06 — Binary Search

Covers: classic search, boundary search, rotated array, answer-space search
"""

from typing import List


# ─── Classic Binary Search ────────────────────────────────────────────────────

def binary_search(nums: List[int], target: int) -> int:
    """
    LeetCode 704 — Binary Search.

    Time:  O(log n)
    Space: O(1)

    >>> binary_search([-1,0,3,5,9,12], 9)
    4
    >>> binary_search([-1,0,3,5,9,12], 2)
    -1
    """
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# ─── Boundary Binary Search ───────────────────────────────────────────────────

def find_first_occurrence(nums: List[int], target: int) -> int:
    """
    Find leftmost index where nums[i] == target. Returns -1 if not found.

    Time:  O(log n)
    Space: O(1)

    >>> find_first_occurrence([5,7,7,8,8,10], 8)
    3
    """
    lo, hi, result = 0, len(nums) - 1, -1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            result = mid
            hi = mid - 1  # search left for earlier occurrence
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return result


def find_last_occurrence(nums: List[int], target: int) -> int:
    """
    Find rightmost index where nums[i] == target. Returns -1 if not found.

    Time:  O(log n)
    Space: O(1)

    >>> find_last_occurrence([5,7,7,8,8,10], 8)
    4
    """
    lo, hi, result = 0, len(nums) - 1, -1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            result = mid
            lo = mid + 1  # search right for later occurrence
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return result


def search_range(nums: List[int], target: int) -> List[int]:
    """
    LeetCode 34 — Find First and Last Position of Element in Sorted Array.

    Time:  O(log n)
    Space: O(1)

    >>> search_range([5,7,7,8,8,10], 8)
    [3, 4]
    """
    return [find_first_occurrence(nums, target), find_last_occurrence(nums, target)]


# ─── Rotated Array ───────────────────────────────────────────────────────────

def search_rotated(nums: List[int], target: int) -> int:
    """
    LeetCode 33 — Search in Rotated Sorted Array.
    One half is always sorted; use that to decide which half to search.

    Time:  O(log n)
    Space: O(1)

    >>> search_rotated([4,5,6,7,0,1,2], 0)
    4
    >>> search_rotated([4,5,6,7,0,1,2], 3)
    -1
    """
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        # Left half is sorted
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


def find_min_rotated(nums: List[int]) -> int:
    """
    LeetCode 153 — Find Minimum in Rotated Sorted Array.

    Time:  O(log n)
    Space: O(1)

    >>> find_min_rotated([3,4,5,1,2])
    1
    >>> find_min_rotated([4,5,6,7,0,1,2])
    0
    """
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1  # min is in right half
        else:
            hi = mid      # mid could be the min
    return nums[lo]


# ─── Binary Search on Answer Space ───────────────────────────────────────────

def koko_eating_bananas(piles: List[int], h: int) -> int:
    """
    LeetCode 875 — Koko Eating Bananas.
    Find minimum eating speed k such that all bananas eaten in h hours.

    Binary search on k in [1, max(piles)].

    Time:  O(n log m)  where m = max(piles)
    Space: O(1)

    >>> koko_eating_bananas([3,6,7,11], 8)
    4
    """
    import math

    def can_finish(speed: int) -> bool:
        return sum(math.ceil(p / speed) for p in piles) <= h

    lo, hi = 1, max(piles)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if can_finish(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def ship_capacity(weights: List[int], days: int) -> int:
    """
    LeetCode 1011 — Capacity To Ship Packages Within D Days.
    Find minimum capacity to ship all packages in `days` days.

    Time:  O(n log(sum(weights)))
    Space: O(1)

    >>> ship_capacity([1,2,3,4,5,6,7,8,9,10], 5)
    15
    """
    def can_ship(capacity: int) -> bool:
        day_count, current = 1, 0
        for w in weights:
            if current + w > capacity:
                day_count += 1
                current = 0
            current += w
        return day_count <= days

    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if can_ship(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert search_rotated([4,5,6,7,0,1,2], 0) == 4
    assert find_min_rotated([3,4,5,1,2]) == 1
    assert koko_eating_bananas([3,6,7,11], 8) == 4
    assert ship_capacity([1,2,3,4,5,6,7,8,9,10], 5) == 15
    print("All binary_search checks passed.")
