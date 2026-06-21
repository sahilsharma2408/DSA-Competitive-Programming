"""
Heap Patterns
Module 08 — Heaps

Covers: Min/Max Heap, Top-K, Two-Heap (Median), K-way merge
"""

import heapq
from typing import List, Optional
from collections import Counter


# ─── Heap from Scratch ────────────────────────────────────────────────────────

class MinHeap:
    """
    Min-Heap implementation from scratch.
    Python's heapq module provides the same functionality.

    All operations: O(log n)  |  Build: O(n)
    """

    def __init__(self):
        self._data: List[int] = []

    def push(self, val: int) -> None:
        """Time: O(log n)"""
        self._data.append(val)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> int:
        """Time: O(log n)"""
        if len(self._data) == 1:
            return self._data.pop()
        root = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return root

    def peek(self) -> int:
        """Time: O(1)"""
        return self._data[0]

    def __len__(self) -> int:
        return len(self._data)

    def _sift_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if self._data[parent] > self._data[i]:
                self._data[parent], self._data[i] = self._data[i], self._data[parent]
                i = parent
            else:
                break

    def _sift_down(self, i: int) -> None:
        n = len(self._data)
        while True:
            smallest = i
            for child in [2 * i + 1, 2 * i + 2]:
                if child < n and self._data[child] < self._data[smallest]:
                    smallest = child
            if smallest == i:
                break
            self._data[i], self._data[smallest] = self._data[smallest], self._data[i]
            i = smallest

    @classmethod
    def heapify(cls, arr: List[int]) -> 'MinHeap':
        """Build heap in O(n) using sift-down from n//2-1 to 0."""
        h = cls()
        h._data = arr[:]
        for i in range(len(h._data) // 2 - 1, -1, -1):
            h._sift_down(i)
        return h


# ─── Top-K Patterns ──────────────────────────────────────────────────────────

def find_kth_largest(nums: List[int], k: int) -> int:
    """
    LeetCode 215 — Kth Largest Element in an Array.
    Maintain a min-heap of size k; top = kth largest.

    Time:  O(n log k)
    Space: O(k)

    >>> find_kth_largest([3,2,1,5,6,4], 2)
    5
    """
    heap: List[int] = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """
    LeetCode 347 — Top K Frequent Elements.

    Time:  O(n log k)
    Space: O(n)

    >>> sorted(top_k_frequent([1,1,1,2,2,3], 2))
    [1, 2]
    """
    count = Counter(nums)
    # min-heap of (frequency, value); keep top-k
    heap: List[tuple] = []
    for val, freq in count.items():
        heapq.heappush(heap, (freq, val))
        if len(heap) > k:
            heapq.heappop(heap)
    return [val for freq, val in heap]


def last_stone_weight(stones: List[int]) -> int:
    """
    LeetCode 1046 — Last Stone Weight.
    Repeatedly smash the two heaviest stones.

    Time:  O(n log n)
    Space: O(n)

    >>> last_stone_weight([2,7,4,1,8,1])
    1
    """
    # Max-heap via negation
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        y = -heapq.heappop(heap)
        x = -heapq.heappop(heap)
        if x != y:
            heapq.heappush(heap, -(y - x))
    return -heap[0] if heap else 0


# ─── Two-Heap: Median of Data Stream ─────────────────────────────────────────

class MedianFinder:
    """
    LeetCode 295 — Find Median from Data Stream (Hard).
    Two heaps: max-heap for lower half, min-heap for upper half.

    Invariant:
      - len(lo) == len(hi) or len(lo) == len(hi) + 1
      - max(lo) <= min(hi)

    Time:  O(log n) per addNum, O(1) per findMedian
    Space: O(n)
    """

    def __init__(self):
        self.lo: List[int] = []  # max-heap (negated)
        self.hi: List[int] = []  # min-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        # Balance: ensure max(lo) <= min(hi)
        if self.hi and -self.lo[0] > self.hi[0]:
            heapq.heappush(self.hi, -heapq.heappop(self.lo))
        # Balance sizes
        if len(self.lo) > len(self.hi) + 1:
            heapq.heappush(self.hi, -heapq.heappop(self.lo))
        elif len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self) -> float:
        if len(self.lo) > len(self.hi):
            return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2.0


# ─── K-way Merge ─────────────────────────────────────────────────────────────

def merge_k_sorted_lists_heap(lists: List[List[int]]) -> List[int]:
    """
    Merge k sorted lists using a min-heap.
    (Linked list version in Module-04.)

    Time:  O(N log k)  where N = total elements
    Space: O(k)

    >>> merge_k_sorted_lists_heap([[1,4,5],[1,3,4],[2,6]])
    [1, 1, 2, 3, 4, 4, 5, 6]
    """
    heap: List[tuple] = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))

    result = []
    while heap:
        val, list_idx, elem_idx = heapq.heappop(heap)
        result.append(val)
        next_idx = elem_idx + 1
        if next_idx < len(lists[list_idx]):
            heapq.heappush(heap, (lists[list_idx][next_idx], list_idx, next_idx))
    return result


if __name__ == "__main__":
    import doctest
    doctest.testmod()

    # MinHeap smoke test
    h = MinHeap.heapify([5, 3, 1, 4, 2])
    assert h.pop() == 1
    assert h.pop() == 2

    # MedianFinder
    mf = MedianFinder()
    mf.addNum(1); mf.addNum(2)
    assert mf.findMedian() == 1.5
    mf.addNum(3)
    assert mf.findMedian() == 2.0

    print("All heaps checks passed.")
