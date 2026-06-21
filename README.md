# DSA + Competitive Programming — Complete Course

A comprehensive 22-module course covering Data Structures, Algorithms, and Competitive Programming.
Every module includes lecture notes, a problem list, and production-quality Python + C++ implementations.

---

## Course Overview

| Module | Topic | Phase | Days |
|--------|-------|-------|------|
| 01 | Foundations (Big-O, UMPIRE) | Fundamentals | 3 |
| 02 | Arrays & Strings (Two Pointer, Sliding Window) | Fundamentals | 5 |
| 03 | Hashing (HashMap, HashSet patterns) | Fundamentals | 3 |
| 04 | Linked Lists (Singly/Doubly, LRU Cache) | Fundamentals | 4 |
| 05 | Stacks & Queues (Monotonic Stack, Deque) | Fundamentals | 3 |
| 06 | Binary Search (Sorted, Rotated, Answer Space) | Fundamentals | 4 |
| 07 | Trees (DFS/BFS, BST, LCA, Serialize) | Interview Depth | 6 |
| 08 | Heaps (Top-K, Two-Heap, K-way Merge) | Interview Depth | 3 |
| 09 | Graphs (BFS/DFS, Topo Sort, Dijkstra) | Interview Depth | 7 |
| 10 | Backtracking (Subsets, Perms, N-Queens) | Interview Depth | 4 |
| 11 | Greedy (Intervals, Jump Game, Gas Station) | Interview Depth | 3 |
| 12 | DP I (1D DP, LIS, String DP, Coin Change) | Interview Depth | 7 |
| 13 | DP II (2D DP, Knapsack, State Machine) | Interview Depth | 6 |
| 14 | Advanced DP (Bitmask, Tree DP, Digit DP) | Competitive Programming | 5 |
| 15 | Tries (Prefix Tree, XOR Trie) | Interview Depth | 3 |
| 16 | Bit Manipulation (XOR tricks, bit masks) | Competitive Programming | 3 |
| 17 | DSU — Union-Find (Rank + Path Compression) | Interview Depth | 3 |
| 18 | Advanced Graphs (MST, SCC, Max Flow, Bridges) | Competitive Programming | 6 |
| 19 | Segment Trees & BIT (Lazy Propagation) | Competitive Programming | 5 |
| 20 | String Algorithms (KMP, Z-Algo, Manacher) | Competitive Programming | 5 |
| 21 | Math & Number Theory (Sieve, Binary Exp) | Competitive Programming | 4 |
| 22 | CP Contest Strategies (Templates, Tips) | Competitive Programming | Ongoing |

**Total: ~100 days** (studying 2-3 hours/day)

---

## Phase Breakdown

### Phase 1 — Fundamentals (Modules 01–06)
Core building blocks every developer needs. Focus on mastering these before moving forward.
LeetCode Easy → Medium transition.

### Phase 2 — Interview Depth (Modules 07–15, 17)
Patterns that appear in FAANG/top-tech interviews. Heavy problem practice required.
LeetCode Medium → Hard. Mock interviews recommended.

### Phase 3 — Competitive Programming (Modules 14, 16, 18–22)
Advanced topics for competitive programming. Requires strong foundation from Phases 1 & 2.
Codeforces Div 2 C/D/E level problems.

---

## Prerequisites

- Basic programming in Python or C++
- Understanding of recursion
- Comfortable with loops, arrays, functions

---

## How to Use This Repo

### Study Each Module
1. Read `Module-XX/README.md` for concepts, complexity tables, and problem lists
2. Study the Python implementation in `code/python/`
3. Study the C++ implementation in `code/cpp/`
4. Solve the LeetCode problems listed (attempt before looking at solutions)

### Running the Code

**Python:**
```bash
python3 Module-02-Arrays-Strings/code/python/two_pointer.py
```

**C++:**
```bash
g++ -std=c++17 -O2 -o sol Module-09-Graphs/code/cpp/graph.cpp
./sol
```

### Recommended Study Order
1. Start with Module 01 no matter your level
2. Never skip a module — each builds on previous
3. For each LeetCode problem: 25-min attempt → look at hints → 25-min attempt → look at solution
4. Implement solutions from memory, not by copying

---

## Repository Structure

```
DSA-Competitive-Programming/
├── README.md                          (this file)
├── Module-01-Foundations/
│   ├── README.md                      (concepts, complexity, problems)
│   └── code/
│       ├── python/big_o_examples.py
│       └── cpp/big_o_examples.cpp
├── Module-02-Arrays-Strings/
│   ├── README.md
│   └── code/
│       ├── python/
│       │   ├── two_pointer.py
│       │   └── sliding_window.py
│       └── cpp/arrays_strings.cpp
...
└── Module-22-CP-Contest-Strategies/
    ├── README.md
    └── code/
        ├── python/contest_template.py
        └── cpp/contest_template.cpp
```

---

## Contributing

Problems, bugs, or improvements? Open an issue or PR.

---

*Built for systematic mastery of DSA and Competitive Programming.*
