"""
Stacks & Queues Patterns
Module 05 — Stacks & Queues

Covers: Stack, Queue, Monotonic Stack, Deque, MinStack
"""

from typing import List
from collections import deque


# ─── Classic Stack Problems ──────────────────────────────────────────────────

def is_valid_parentheses(s: str) -> bool:
    """
    LeetCode 20 — Valid Parentheses.

    Time:  O(n)
    Space: O(n)

    >>> is_valid_parentheses("()[]{}")
    True
    >>> is_valid_parentheses("([)]")
    False
    """
    stack = []
    closing = {')': '(', '}': '{', ']': '['}
    for ch in s:
        if ch in closing:
            if not stack or stack[-1] != closing[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return len(stack) == 0


def eval_rpn(tokens: List[str]) -> int:
    """
    LeetCode 150 — Evaluate Reverse Polish Notation.

    Time:  O(n)
    Space: O(n)

    >>> eval_rpn(["2","1","+","3","*"])
    9
    >>> eval_rpn(["4","13","5","/","+"])
    6
    """
    stack = []
    ops = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: int(a / b),  # truncate toward zero
    }
    for token in tokens:
        if token in ops:
            b, a = stack.pop(), stack.pop()
            stack.append(ops[token](a, b))
        else:
            stack.append(int(token))
    return stack[0]


class MinStack:
    """
    LeetCode 155 — Min Stack.
    O(1) push, pop, top, getMin.

    Uses an auxiliary stack that tracks the current minimum.
    """

    def __init__(self):
        self.stack: List[int] = []
        self.min_stack: List[int] = []

    def push(self, val: int) -> None:
        """Time: O(1)"""
        self.stack.append(val)
        min_val = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(min_val)

    def pop(self) -> None:
        """Time: O(1)"""
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        """Time: O(1)"""
        return self.stack[-1]

    def getMin(self) -> int:
        """Time: O(1)"""
        return self.min_stack[-1]


# ─── Monotonic Stack ─────────────────────────────────────────────────────────

def daily_temperatures(temperatures: List[int]) -> List[int]:
    """
    LeetCode 739 — Daily Temperatures.
    For each day, find the number of days until a warmer temperature.

    Monotonic decreasing stack (stores indices).

    Time:  O(n)
    Space: O(n)

    >>> daily_temperatures([73,74,75,71,69,72,76,73])
    [1, 1, 4, 2, 1, 1, 0, 0]
    """
    result = [0] * len(temperatures)
    stack = []  # indices of temperatures in decreasing order
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    """
    LeetCode 496 — Next Greater Element I.
    For each element in nums1, find next greater in nums2.

    Time:  O(m + n)
    Space: O(n)

    >>> next_greater_element([4,1,2],[1,3,4,2])
    [-1, 3, -1]
    """
    next_greater: dict[int, int] = {}
    stack = []
    for num in nums2:
        while stack and stack[-1] < num:
            next_greater[stack.pop()] = num
        stack.append(num)
    # remaining in stack have no next greater
    for num in stack:
        next_greater[num] = -1
    return [next_greater[n] for n in nums1]


def largest_rectangle_histogram(heights: List[int]) -> int:
    """
    LeetCode 84 — Largest Rectangle in Histogram (Hard).
    Monotonic increasing stack.

    For each bar, find the leftmost boundary where it's the shortest bar.

    Time:  O(n)
    Space: O(n)

    >>> largest_rectangle_histogram([2,1,5,6,2,3])
    10
    """
    stack = []  # (index, height) — index = how far left we can extend
    max_area = 0
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            max_area = max(max_area, height * (i - idx))
            start = idx
        stack.append((start, h))
    # remaining bars extend to the end
    for idx, height in stack:
        max_area = max(max_area, height * (len(heights) - idx))
    return max_area


# ─── Deque: Sliding Window Maximum ───────────────────────────────────────────

def sliding_window_maximum(nums: List[int], k: int) -> List[int]:
    """
    LeetCode 239 — Sliding Window Maximum (Hard).
    Deque maintains indices of potentially useful elements (decreasing by value).

    Time:  O(n)
    Space: O(k)

    >>> sliding_window_maximum([1,3,-1,-3,5,3,6,7], 3)
    [3, 3, 5, 5, 6, 7]
    """
    dq: deque = deque()  # stores indices
    result = []
    for i, num in enumerate(nums):
        # Remove elements outside window
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        # Maintain decreasing order: pop smaller elements from back
        while dq and nums[dq[-1]] <= num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


if __name__ == "__main__":
    import doctest
    doctest.testmod()

    ms = MinStack()
    ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.getMin() == -2

    assert largest_rectangle_histogram([2,1,5,6,2,3]) == 10
    assert sliding_window_maximum([1,3,-1,-3,5,3,6,7], 3) == [3,3,5,5,6,7]
    print("All stacks_queues checks passed.")
