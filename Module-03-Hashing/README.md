# Module 03 — Hashing

**Phase:** Fundamentals | **Estimated Days:** 3

## Key Concepts
- Hash function design (polynomial rolling hash)
- Collision resolution: chaining vs open addressing
- HashMap / HashSet patterns
- Frequency counting
- Grouping by key (anagram grouping, isomorphic strings)
- Two-pass vs one-pass hash patterns

## Time Complexity Table

| Operation | Average | Worst |
|-----------|---------|-------|
| Insert | O(1) | O(n) |
| Delete | O(1) | O(n) |
| Lookup | O(1) | O(n) |
| Build from n items | O(n) | O(n²) |

## LeetCode Problems
| # | Problem | Difficulty |
|---|---------|------------|
| 1 | Two Sum | Easy |
| 49 | Group Anagrams | Medium |
| 128 | Longest Consecutive Sequence | Medium |
| 383 | Ransom Note | Easy |
| 205 | Isomorphic Strings | Easy |
| 290 | Word Pattern | Easy |
| 36 | Valid Sudoku | Medium |
| 350 | Intersection of Two Arrays II | Easy |

## Resources
- 📹 NeetCode Group Anagrams: https://www.youtube.com/watch?v=vzdNOK2oB2E
- 📹 Back To Back SWE Hashing: https://www.youtube.com/watch?v=shs0KM3wKv8

## Patterns to Know
```python
# Frequency counter
from collections import Counter
count = Counter(iterable)

# Grouping pattern
from collections import defaultdict
groups = defaultdict(list)
for item in items:
    key = compute_key(item)
    groups[key].append(item)

# Seen set for O(1) lookup
seen = set()
for x in arr:
    if x in seen: ...
    seen.add(x)
```
