# Module 20 — String Algorithms

**Phase:** Competitive Programming | **Estimated Days:** 5

## Key Concepts
- KMP (Knuth-Morris-Pratt) pattern matching
- Z-Algorithm (pattern matching, string compression)
- Suffix Arrays (suffix sorting, LCP array)
- Rolling Hash (Rabin-Karp)
- Manacher's Algorithm (palindromes in O(n))

## Time Complexity Table

| Algorithm | Time | Space |
|-----------|------|-------|
| Naive pattern search | O(nm) | O(1) |
| KMP | O(n + m) | O(m) |
| Z-Algorithm | O(n + m) | O(n + m) |
| Rabin-Karp | O(n + m) avg | O(1) |
| Suffix Array (SA-IS) | O(n) | O(n) |
| Manacher | O(n) | O(n) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 28 | Find the Index of First Occurrence | Easy | KMP |
| 459 | Repeated Substring Pattern | Easy | KMP |
| 214 | Shortest Palindrome | Hard | KMP/Z |
| 1392 | Longest Happy Prefix | Hard | KMP |
| 1044 | Longest Duplicate Substring | Hard | Suffix Array |
| 5 | Longest Palindromic Substring | Medium | Manacher |

## Resources
- 📹 Abdul Bari KMP: https://www.youtube.com/watch?v=V5-7GzOfADQ
- 📹 Z-Algorithm: https://www.youtube.com/watch?v=CpZh4eF8QBw
- 📹 Manacher's Algorithm: https://www.youtube.com/watch?v=nbTSfrEfo6M
