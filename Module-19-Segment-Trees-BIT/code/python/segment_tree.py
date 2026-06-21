"""
Segment Tree and Binary Indexed Tree (Fenwick Tree)
Module 19 — Segment Trees & BIT
"""

from typing import List, Callable


# ─── Segment Tree ────────────────────────────────────────────────────────────

class SegmentTree:
    """
    Segment Tree with lazy propagation for range sum queries and range updates.

    Time:  O(n) build, O(log n) query/update
    Space: O(4n)
    """

    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)
        if nums:
            self._build(nums, 0, 0, self.n - 1)

    def _build(self, nums: List[int], node: int, start: int, end: int) -> None:
        if start == end:
            self.tree[node] = nums[start]
        else:
            mid = (start + end) // 2
            self._build(nums, 2*node+1, start, mid)
            self._build(nums, 2*node+2, mid+1, end)
            self.tree[node] = self.tree[2*node+1] + self.tree[2*node+2]

    def _push_down(self, node: int, start: int, end: int) -> None:
        if self.lazy[node] != 0:
            mid = (start + end) // 2
            # Update children
            self.tree[2*node+1] += self.lazy[node] * (mid - start + 1)
            self.tree[2*node+2] += self.lazy[node] * (end - mid)
            self.lazy[2*node+1] += self.lazy[node]
            self.lazy[2*node+2] += self.lazy[node]
            self.lazy[node] = 0

    def update_point(self, idx: int, val: int) -> None:
        """Point update: set nums[idx] = val. Time: O(log n)"""
        self._update_point(0, 0, self.n - 1, idx, val)

    def _update_point(self, node: int, start: int, end: int, idx: int, val: int) -> None:
        if start == end:
            self.tree[node] = val
            return
        mid = (start + end) // 2
        if idx <= mid:
            self._update_point(2*node+1, start, mid, idx, val)
        else:
            self._update_point(2*node+2, mid+1, end, idx, val)
        self.tree[node] = self.tree[2*node+1] + self.tree[2*node+2]

    def update_range(self, l: int, r: int, val: int) -> None:
        """Range update: add val to nums[l..r]. Time: O(log n)"""
        self._update_range(0, 0, self.n - 1, l, r, val)

    def _update_range(self, node: int, start: int, end: int, l: int, r: int, val: int) -> None:
        if r < start or end < l:
            return
        if l <= start and end <= r:
            self.tree[node] += val * (end - start + 1)
            self.lazy[node] += val
            return
        self._push_down(node, start, end)
        mid = (start + end) // 2
        self._update_range(2*node+1, start, mid, l, r, val)
        self._update_range(2*node+2, mid+1, end, l, r, val)
        self.tree[node] = self.tree[2*node+1] + self.tree[2*node+2]

    def query_range(self, l: int, r: int) -> int:
        """Range sum query nums[l..r]. Time: O(log n)"""
        return self._query(0, 0, self.n - 1, l, r)

    def _query(self, node: int, start: int, end: int, l: int, r: int) -> int:
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        self._push_down(node, start, end)
        mid = (start + end) // 2
        return self._query(2*node+1, start, mid, l, r) + \
               self._query(2*node+2, mid+1, end, l, r)


# ─── Fenwick Tree (BIT) ──────────────────────────────────────────────────────

class BIT:
    """
    Binary Indexed Tree (Fenwick Tree).
    1-indexed. Supports prefix sum queries and point updates.

    Time:  O(n log n) build, O(log n) query/update
    Space: O(n)
    """

    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)

    @classmethod
    def from_array(cls, nums: List[int]) -> 'BIT':
        """Build BIT from array in O(n) time."""
        bit = cls(len(nums))
        for i, v in enumerate(nums):
            bit.update(i + 1, v)
        return bit

    def update(self, i: int, delta: int) -> None:
        """
        Add delta to position i (1-indexed).
        Time: O(log n)
        """
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)  # move to next responsible node

    def query(self, i: int) -> int:
        """
        Prefix sum [1..i] (1-indexed).
        Time: O(log n)
        """
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)  # move to parent
        return s

    def range_query(self, l: int, r: int) -> int:
        """Sum of nums[l..r] (1-indexed). Time: O(log n)"""
        return self.query(r) - self.query(l - 1)


class NumArray:
    """
    LeetCode 307 — Range Sum Query - Mutable.
    Uses BIT for O(log n) updates and queries.
    """

    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.nums = nums[:]
        self.bit = BIT.from_array(nums)

    def update(self, index: int, val: int) -> None:
        """Time: O(log n)"""
        delta = val - self.nums[index]
        self.nums[index] = val
        self.bit.update(index + 1, delta)

    def sumRange(self, left: int, right: int) -> int:
        """Time: O(log n)"""
        return self.bit.range_query(left + 1, right + 1)


def count_smaller(nums: List[int]) -> List[int]:
    """
    LeetCode 315 — Count of Smaller Numbers After Self.
    Use coordinate compression + BIT.

    Time:  O(n log n)
    Space: O(n)

    >>> count_smaller([5,2,6,1])
    [2, 1, 1, 0]
    """
    # Coordinate compress
    sorted_unique = sorted(set(nums))
    rank = {v: i + 1 for i, v in enumerate(sorted_unique)}
    n = len(nums)
    bit = BIT(len(sorted_unique))
    result = []
    for num in reversed(nums):
        r = rank[num]
        result.append(bit.query(r - 1))
        bit.update(r, 1)
    return result[::-1]


if __name__ == "__main__":
    # Segment Tree tests
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    assert st.query_range(0, 2) == 9
    assert st.query_range(2, 5) == 32
    st.update_point(1, 10)
    assert st.query_range(0, 2) == 16

    # Range update with lazy propagation
    st2 = SegmentTree([1, 2, 3, 4, 5])
    st2.update_range(1, 3, 10)
    assert st2.query_range(1, 3) == 39  # (2+10)+(3+10)+(4+10)

    # BIT tests
    bit = BIT.from_array([1, 2, 3, 4, 5])
    assert bit.range_query(1, 3) == 6
    bit.update(2, 5)
    assert bit.range_query(1, 3) == 11

    # NumArray
    na = NumArray([1, 3, 5])
    assert na.sumRange(0, 2) == 9
    na.update(1, 2)
    assert na.sumRange(0, 2) == 8

    # Count smaller
    assert count_smaller([5,2,6,1]) == [2,1,1,0]

    print("All segment_tree/BIT checks passed.")
