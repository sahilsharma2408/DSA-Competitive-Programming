# Module 11 — Greedy Algorithms

**Phase:** Interview Depth | **Estimated Days:** 3

## Key Concepts
- Greedy choice property: locally optimal choices lead to globally optimal solution
- Exchange argument for proofs
- Interval scheduling problems
- Jump game patterns
- Activity selection

## Time Complexity Table

| Problem | Time | Space |
|---------|------|-------|
| Merge Intervals | O(n log n) | O(n) |
| Non-overlapping Intervals | O(n log n) | O(1) |
| Meeting Rooms II | O(n log n) | O(n) |
| Jump Game | O(n) | O(1) |
| Gas Station | O(n) | O(1) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 55 | Jump Game | Medium | Greedy |
| 45 | Jump Game II | Medium | Greedy |
| 56 | Merge Intervals | Medium | Intervals |
| 57 | Insert Interval | Medium | Intervals |
| 435 | Non-overlapping Intervals | Medium | Intervals |
| 134 | Gas Station | Medium | Greedy |
| 763 | Partition Labels | Medium | Greedy |
| 846 | Hand of Straights | Medium | Greedy |
| 1029 | Two City Scheduling | Medium | Greedy |

## Resources
- 📹 NeetCode Merge Intervals: https://www.youtube.com/watch?v=44H3cEC2fFM
- 📹 NeetCode Greedy: https://www.youtube.com/watch?v=FJ0THQLRiRc

## Patterns to Know
```python
# Interval merge pattern
intervals.sort(key=lambda x: x[0])
merged = [intervals[0]]
for start, end in intervals[1:]:
    if start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)
    else:
        merged.append([start, end])

# Non-overlapping: keep interval with earliest end
intervals.sort(key=lambda x: x[1])
end = intervals[0][1]
count = 0
for start, e in intervals[1:]:
    if start < end:
        count += 1  # must remove this
    else:
        end = e
```
