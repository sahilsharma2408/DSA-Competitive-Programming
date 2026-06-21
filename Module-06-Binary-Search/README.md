# Module 06 — Binary Search

**Phase:** Fundamentals | **Estimated Days:** 4

## Key Concepts
- Classic binary search on sorted array
- Binary search on answer space (minimize/maximize)
- Left-most and right-most boundary variants
- Rotated sorted array
- 2D binary search

## Time Complexity Table

| Variant | Time | Space |
|---------|------|-------|
| Classic binary search | O(log n) | O(1) |
| Search insert position | O(log n) | O(1) |
| Find first/last occurrence | O(log n) | O(1) |
| Search in rotated array | O(log n) | O(1) |
| Binary search on answer | O(log(range) × f(n)) | O(1) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 704 | Binary Search | Easy | Classic |
| 35 | Search Insert Position | Easy | Classic |
| 34 | Find First and Last Position | Medium | Boundary |
| 33 | Search in Rotated Sorted Array | Medium | Rotated |
| 81 | Search in Rotated Sorted Array II | Medium | Rotated |
| 153 | Find Minimum in Rotated Sorted Array | Medium | Rotated |
| 875 | Koko Eating Bananas | Medium | Answer Space |
| 1011 | Capacity To Ship Packages | Medium | Answer Space |
| 410 | Split Array Largest Sum | Hard | Answer Space |
| 4 | Median of Two Sorted Arrays | Hard | Binary Search |

## Resources
- 📹 NeetCode Binary Search: https://www.youtube.com/watch?v=s4DPM8ct1pI
- 📹 Errichto Binary Search: https://www.youtube.com/watch?v=GU7DpgHINWQ

## Patterns to Know
```python
# Universal binary search template
lo, hi = <search_space_start>, <search_space_end>
while lo < hi:          # or lo <= hi depending on variant
    mid = lo + (hi - lo) // 2
    if feasible(mid):
        hi = mid        # search left (find leftmost True)
    else:
        lo = mid + 1    # search right

# Binary search on answer space
def feasible(speed: int) -> bool:
    # check if answer 'speed' satisfies the constraint
    ...

lo, hi = min_possible, max_possible
while lo < hi:
    mid = lo + (hi - lo) // 2
    if feasible(mid):
        hi = mid
    else:
        lo = mid + 1
```
