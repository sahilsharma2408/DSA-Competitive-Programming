# Module 16 — Bit Manipulation

**Phase:** Competitive Programming | **Estimated Days:** 3

## Key Concepts
- Basic bit operations: AND, OR, XOR, NOT, shifts
- XOR properties: a⊕a=0, a⊕0=a, commutative
- Bit tricks: clear lowest set bit, isolate lowest set bit
- Brian Kernighan's algorithm (count set bits)
- Power of 2 checks
- Bit masking for subset enumeration

## Bit Operations Cheat Sheet

| Operation | Expression |
|-----------|-----------|
| Get bit i | (n >> i) & 1 |
| Set bit i | n \| (1 << i) |
| Clear bit i | n & ~(1 << i) |
| Toggle bit i | n ^ (1 << i) |
| Clear lowest set bit | n & (n - 1) |
| Isolate lowest set bit | n & (-n) |
| Check power of 2 | n & (n-1) == 0 |
| Count set bits | bin(n).count('1') |

## LeetCode Problems
| # | Problem | Difficulty |
|---|---------|------------|
| 136 | Single Number | Easy |
| 137 | Single Number II | Medium |
| 260 | Single Number III | Medium |
| 191 | Number of 1 Bits | Easy |
| 338 | Counting Bits | Easy |
| 268 | Missing Number | Easy |
| 371 | Sum of Two Integers | Medium |
| 190 | Reverse Bits | Easy |

## Resources
- 📹 NeetCode Bit Manipulation: https://www.youtube.com/watch?v=qMPX1AOa83k
- 📹 Errichto Bitwise Ops: https://www.youtube.com/watch?v=xXKL9YBWgCY
