# Module 22 — CP Contest Strategies

**Phase:** Competitive Programming | **Estimated Days:** Ongoing

## Key Concepts
- Contest workflow (read all problems first, time management)
- Template setup (fast I/O, macros, common includes)
- Problem category recognition
- Debugging strategies
- Virtual contest practice

## Contest Workflow
1. **Read all problems** in first 15 minutes, sort by estimated difficulty
2. **Start with easiest** — lock in early points
3. **Timebox each problem** — max 30-45 min before moving on
4. **Test with edge cases** before submitting
5. **After contest** — upsolve problems you couldn't solve

## Codeforces Problem Categories by Rating
| Rating | Category | Typical Patterns |
|--------|----------|-----------------|
| 800–1000 | Implementation | Loops, conditions, arrays |
| 1100–1300 | Greedy | Sorting, simple greedy |
| 1400–1600 | Data Structures | Maps, sets, stacks |
| 1700–1900 | DP, Graphs | Standard DP, BFS/DFS |
| 2000–2200 | Advanced | Segment tree, complex DP |
| 2300+ | Expert | Advanced algorithms |

## Recommended Practice Platforms
- Codeforces: https://codeforces.com/problemset (primary)
- AtCoder: https://atcoder.jp/contests/abs (beginner-friendly)
- CSES Problem Set: https://cses.fi/problemset/ (excellent coverage)
- LeetCode Weekly Contests: https://leetcode.com/contest/

## Resources
- 📹 Errichto CP for beginners: https://www.youtube.com/watch?v=xAeiXy8-9Y8
- 📹 Competitive Programming Tips: https://www.youtube.com/watch?v=bVKHRtafgPc
- 📖 CP Handbook: https://cses.fi/book/book.pdf (free PDF)
- 📖 Competitive Programmer's Handbook: https://cp-algorithms.com/

## Common Bugs to Watch For
- Integer overflow: use `long long` in C++, watch Python is safe
- Off-by-one errors in binary search
- Uninitialized variables
- Wrong modular arithmetic (result + MOD before % MOD for negatives)
- Forgetting to reset global state between test cases

## C++ Contest Template
See `code/cpp/contest_template.cpp`

## Python Contest Tips
See `code/python/contest_template.py`
