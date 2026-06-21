# Module 02 — Arrays & Strings

**Phase:** Fundamentals | **Estimated Days:** 5

## Key Concepts
- Two Pointer technique (opposite ends, same direction)
- Sliding Window (fixed size, variable size)
- Prefix Sums & Difference Arrays
- Kadane's Algorithm (Maximum Subarray)
- String manipulation (palindrome, anagram, substring)

## Time Complexity Table

| Operation | Time | Space |
|-----------|------|-------|
| Two pointer scan | O(n) | O(1) |
| Fixed sliding window | O(n) | O(1) |
| Variable sliding window | O(n) | O(k) |
| Prefix sum build | O(n) | O(n) |
| Prefix sum query | O(1) | — |
| Kadane's | O(n) | O(1) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 125 | Valid Palindrome | Easy | Two Pointer |
| 167 | Two Sum II | Medium | Two Pointer |
| 15 | 3Sum | Medium | Two Pointer |
| 209 | Minimum Size Subarray Sum | Medium | Sliding Window |
| 3 | Longest Substring Without Repeating | Medium | Sliding Window |
| 424 | Longest Repeating Character Replacement | Medium | Sliding Window |
| 76 | Minimum Window Substring | Hard | Sliding Window |
| 53 | Maximum Subarray | Medium | Kadane's |
| 560 | Subarray Sum Equals K | Medium | Prefix Sum |
| 238 | Product of Array Except Self | Medium | Prefix Sum |

## Resources
- 📹 NeetCode Two Pointer: https://www.youtube.com/watch?v=6lX7x1RcLvg
- 📹 NeetCode Sliding Window: https://www.youtube.com/watch?v=MK-NZ4hN7rs

## Patterns to Know
```
# Two pointer template (opposite ends)
lo, hi = 0, len(arr) - 1
while lo < hi:
    if condition: return result
    elif too_small: lo += 1
    else: hi -= 1

# Sliding window template (variable)
left = 0
for right in range(len(s)):
    # expand window
    while window_invalid:
        # shrink window
        left += 1
    # update answer
```
