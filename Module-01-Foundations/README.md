# Module 01 — Foundations

**Phase:** Fundamentals | **Estimated Days:** 3

## Key Concepts
- Big-O Notation (time complexity analysis)
- Space Complexity
- Asymptotic analysis: O, Ω, Θ
- Best / Average / Worst case
- UMPIRE problem-solving framework (Understand, Match, Plan, Implement, Review, Evaluate)
- Recursion basics & call stack

## Time Complexity Cheat Sheet

| Operation | Best | Average | Worst |
|-----------|------|---------|-------|
| Linear scan | O(n) | O(n) | O(n) |
| Binary search | O(1) | O(log n) | O(log n) |
| Nested loop (2) | O(n²) | O(n²) | O(n²) |
| Merge sort | O(n log n) | O(n log n) | O(n log n) |
| Quick sort | O(n log n) | O(n log n) | O(n²) |
| Hash lookup | O(1) | O(1) | O(n) |

## UMPIRE Framework
1. **U**nderstand – Restate the problem, clarify I/O, ask about constraints.
2. **M**atch – Identify patterns (Two Pointer? Sliding Window? DP?)
3. **P**lan – Pseudocode the approach before coding.
4. **I**mplement – Write clean code, name variables well.
5. **R**eview – Trace through examples, edge cases.
6. **E**valuate – State time & space complexity.

## LeetCode Problems
| # | Problem | Difficulty |
|---|---------|------------|
| 1 | Two Sum | Easy |
| 217 | Contains Duplicate | Easy |
| 242 | Valid Anagram | Easy |

## Resources
- 📹 Abdul Bari Big-O: https://www.youtube.com/watch?v=9TlHvipP5yA
- 📖 Big-O Cheatsheet: https://www.bigocheatsheet.com/

## Patterns to Know
- Recognizing O(n log n) vs O(n²) in nested loops
- Amortized analysis (dynamic arrays)
- Recursion tree method for T(n) = 2T(n/2) + O(n)
