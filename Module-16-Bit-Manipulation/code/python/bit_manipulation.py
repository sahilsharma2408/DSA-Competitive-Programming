"""
Bit Manipulation Patterns
Module 16 — Bit Manipulation
"""

from typing import List


# ─── Basic Bit Operations ────────────────────────────────────────────────────

def get_bit(n: int, i: int) -> int:
    """Get i-th bit (0-indexed from LSB)."""
    return (n >> i) & 1

def set_bit(n: int, i: int) -> int:
    """Set i-th bit to 1."""
    return n | (1 << i)

def clear_bit(n: int, i: int) -> int:
    """Clear i-th bit to 0."""
    return n & ~(1 << i)

def toggle_bit(n: int, i: int) -> int:
    """Toggle i-th bit."""
    return n ^ (1 << i)

def is_power_of_two(n: int) -> bool:
    """
    Check if n is a power of 2.
    Powers of 2 have exactly one set bit.

    >>> is_power_of_two(16)
    True
    >>> is_power_of_two(18)
    False
    """
    return n > 0 and (n & (n - 1)) == 0

def count_set_bits(n: int) -> int:
    """
    Brian Kernighan's algorithm: count set bits.
    Each iteration clears the lowest set bit.

    Time:  O(k)  k = number of set bits
    Space: O(1)

    >>> count_set_bits(13)
    3
    """
    count = 0
    while n:
        n &= (n - 1)  # clear lowest set bit
        count += 1
    return count


# ─── XOR Tricks ──────────────────────────────────────────────────────────────

def single_number(nums: List[int]) -> int:
    """
    LeetCode 136 — Single Number.
    Every element appears twice except one. XOR all: duplicates cancel.

    Time:  O(n)
    Space: O(1)

    >>> single_number([4,1,2,1,2])
    4
    """
    result = 0
    for num in nums:
        result ^= num
    return result


def single_number_ii(nums: List[int]) -> int:
    """
    LeetCode 137 — Single Number II.
    Every element appears 3 times except one.
    Track bits appearing once, twice; clear when 3 times.

    Time:  O(n)
    Space: O(1)

    >>> single_number_ii([2,2,3,2])
    3
    """
    ones = twos = 0
    for num in nums:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    return ones


def single_number_iii(nums: List[int]) -> List[int]:
    """
    LeetCode 260 — Single Number III.
    Exactly two elements appear once; rest appear twice.

    Insight: XOR all → xor of two singles.
    Find any set bit → split nums into two groups.

    Time:  O(n)
    Space: O(1)

    >>> sorted(single_number_iii([1,2,1,3,2,5]))
    [3, 5]
    """
    xor = 0
    for num in nums:
        xor ^= num
    # Find rightmost set bit in xor
    diff_bit = xor & (-xor)
    a = 0
    for num in nums:
        if num & diff_bit:
            a ^= num
    return [a, xor ^ a]


def missing_number(nums: List[int]) -> int:
    """
    LeetCode 268 — Missing Number.
    Find missing in [0..n]. XOR with indices.

    Time:  O(n)
    Space: O(1)

    >>> missing_number([3,0,1])
    2
    """
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result


def counting_bits(n: int) -> List[int]:
    """
    LeetCode 338 — Counting Bits.
    dp[i] = number of 1s in binary of i.
    dp[i] = dp[i >> 1] + (i & 1)

    Time:  O(n)
    Space: O(n)

    >>> counting_bits(5)
    [0, 1, 1, 2, 1, 2]
    """
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


def sum_without_arithmetic(a: int, b: int) -> int:
    """
    LeetCode 371 — Sum of Two Integers (no + or -).
    XOR = sum without carry. AND << 1 = carry.

    Time:  O(1)  (32-bit ints)
    Space: O(1)

    >>> sum_without_arithmetic(1, 2)
    3
    """
    mask = 0xFFFFFFFF
    while b & mask:
        carry = (a & b) << 1
        a = a ^ b
        b = carry
    # Handle negative (Python int is unbounded)
    return a if b == 0 else a & mask


def reverse_bits(n: int) -> int:
    """
    LeetCode 190 — Reverse Bits of 32-bit unsigned integer.

    Time:  O(1)
    Space: O(1)

    >>> reverse_bits(0b00000010100101000001111010011100)
    964176192
    """
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


# ─── Subset Enumeration via Bitmask ──────────────────────────────────────────

def enumerate_subsets(n: int) -> List[List[int]]:
    """
    Enumerate all subsets of {0, 1, ..., n-1} using bitmasks.

    Time:  O(2ⁿ × n)
    Space: O(2ⁿ × n)
    """
    subsets = []
    for mask in range(1 << n):
        subset = [i for i in range(n) if mask & (1 << i)]
        subsets.append(subset)
    return subsets


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert single_number_ii([2,2,3,2]) == 3
    assert sorted(single_number_iii([1,2,1,3,2,5])) == [3,5]
    assert missing_number([3,0,1]) == 2
    assert counting_bits(5) == [0,1,1,2,1,2]
    print("All bit_manipulation checks passed.")
