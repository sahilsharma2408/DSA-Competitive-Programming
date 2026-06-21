# Module 05 — Stacks & Queues

**Phase:** Fundamentals | **Estimated Days:** 3

## Key Concepts
- Stack (LIFO) — call stack, DFS, expression evaluation
- Queue (FIFO) — BFS, sliding window maximum
- Monotonic Stack (increasing/decreasing)
- Deque (double-ended queue)
- Min Stack (O(1) minimum)

## Time Complexity Table

| Operation | Stack | Queue | Deque |
|-----------|-------|-------|-------|
| Push/Enqueue | O(1) | O(1) | O(1) |
| Pop/Dequeue | O(1) | O(1) | O(1) |
| Peek/Front | O(1) | O(1) | O(1) |
| Min (MinStack) | O(1) | — | — |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 20 | Valid Parentheses | Easy | Stack |
| 155 | Min Stack | Medium | Stack |
| 150 | Evaluate Reverse Polish Notation | Medium | Stack |
| 84 | Largest Rectangle in Histogram | Hard | Monotonic Stack |
| 739 | Daily Temperatures | Medium | Monotonic Stack |
| 496 | Next Greater Element I | Easy | Monotonic Stack |
| 239 | Sliding Window Maximum | Hard | Deque |
| 225 | Implement Stack using Queues | Easy | Queue |

## Resources
- 📹 Monotonic Stack: https://www.youtube.com/watch?v=Dq_ObZwTY_Q
- 📹 NeetCode Stack Playlist: https://www.youtube.com/watch?v=OE_ZFQ2zqVk

## Patterns to Know
```python
# Monotonic decreasing stack (next greater element)
stack = []  # stores indices
result = [-1] * len(nums)
for i, num in enumerate(nums):
    while stack and nums[stack[-1]] < num:
        result[stack.pop()] = num
    stack.append(i)

# Sliding window maximum (deque of indices)
from collections import deque
dq = deque()
for i in range(len(nums)):
    while dq and nums[dq[-1]] <= nums[i]:
        dq.pop()
    dq.append(i)
    if dq[0] < i - k + 1:
        dq.popleft()
```
