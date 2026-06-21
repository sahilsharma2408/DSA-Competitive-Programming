"""
Two Pointer Patterns
Module 02 — Arrays & Strings

Covers:
  - Opposite-ends two pointer
  - Same-direction two pointer (fast/slow)
  - Classic LeetCode problems
"""

from typing import List


# ─── Template: Opposite-Ends Two Pointer ────────────────────────────────────

def two_pointer_opposite_template(arr: List[int]) -> bool:
    """
    Generic template for opposite-ends two pointer.
    Typically used on SORTED arrays.

    Time: O(n)   Space: O(1)
    """
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        current = arr[lo] + arr[hi]
        if current == 0:       # replace with your condition
            return True
        elif current < 0:
            lo += 1
        else:
            hi -= 1
    return False


def is_palindrome(s: str) -> bool:
    """
    LeetCode 125 — Valid Palindrome.
    Ignore non-alphanumeric, case-insensitive.

    Time:  O(n)
    Space: O(1)

    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    >>> is_palindrome("race a car")
    False
    """
    lo, hi = 0, len(s) - 1
    while lo < hi:
        while lo < hi and not s[lo].isalnum():
            lo += 1
        while lo < hi and not s[hi].isalnum():
            hi -= 1
        if s[lo].lower() != s[hi].lower():
            return False
        lo += 1; hi -= 1
    return True


def two_sum_sorted(numbers: List[int], target: int) -> List[int]:
    """
    LeetCode 167 — Two Sum II (sorted array, 1-indexed output).

    Time:  O(n)
    Space: O(1)

    >>> two_sum_sorted([2, 7, 11, 15], 9)
    [1, 2]
    """
    lo, hi = 0, len(numbers) - 1
    while lo < hi:
        s = numbers[lo] + numbers[hi]
        if s == target:
            return [lo + 1, hi + 1]
        elif s < target:
            lo += 1
        else:
            hi -= 1
    return []


def three_sum(nums: List[int]) -> List[List[int]]:
    """
    LeetCode 15 — 3Sum. Find all unique triplets that sum to zero.

    Sort first, then fix one element and use two-pointer for the rest.

    Time:  O(n²)
    Space: O(1)  (output excluded)

    >>> sorted(three_sum([-1, 0, 1, 2, -1, -4]))
    [[-1, -1, 2], [-1, 0, 1]]
    """
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue  # skip duplicates for first element
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            s = nums[i] + nums[lo] + nums[hi]
            if s == 0:
                result.append([nums[i], nums[lo], nums[hi]])
                while lo < hi and nums[lo] == nums[lo + 1]:
                    lo += 1
                while lo < hi and nums[hi] == nums[hi - 1]:
                    hi -= 1
                lo += 1; hi -= 1
            elif s < 0:
                lo += 1
            else:
                hi -= 1
    return result


def container_with_most_water(height: List[int]) -> int:
    """
    LeetCode 11 — Container With Most Water.

    Always move the shorter wall inward.

    Time:  O(n)
    Space: O(1)

    >>> container_with_most_water([1,8,6,2,5,4,8,3,7])
    49
    """
    lo, hi = 0, len(height) - 1
    max_water = 0
    while lo < hi:
        water = min(height[lo], height[hi]) * (hi - lo)
        max_water = max(max_water, water)
        if height[lo] < height[hi]:
            lo += 1
        else:
            hi -= 1
    return max_water


def trap_rain_water(height: List[int]) -> int:
    """
    LeetCode 42 — Trapping Rain Water.
    Two pointer approach: track max_left and max_right.

    Time:  O(n)
    Space: O(1)

    >>> trap_rain_water([0,1,0,2,1,0,1,3,2,1,2,1])
    6
    """
    lo, hi = 0, len(height) - 1
    max_left = max_right = water = 0
    while lo < hi:
        if height[lo] < height[hi]:
            if height[lo] >= max_left:
                max_left = height[lo]
            else:
                water += max_left - height[lo]
            lo += 1
        else:
            if height[hi] >= max_right:
                max_right = height[hi]
            else:
                water += max_right - height[hi]
            hi -= 1
    return water


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert three_sum([-1,0,1,2,-1,-4]) == [[-1,-1,2],[-1,0,1]]
    assert trap_rain_water([0,1,0,2,1,0,1,3,2,1,2,1]) == 6
    print("All two_pointer checks passed.")
