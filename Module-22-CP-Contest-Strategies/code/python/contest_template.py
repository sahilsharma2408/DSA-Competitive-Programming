"""
Python Competitive Programming Template
Module 22 — CP Contest Strategies

Usage: Copy this template for each problem.
Python is slower than C++ (~5-10x), so be careful with O(n²) for n > 10^4.
Use PyPy if available on the judge.
"""

import sys
from typing import List, Tuple
from collections import defaultdict, deque, Counter
from heapq import heappush, heappop, heapify
from bisect import bisect_left, bisect_right
from math import gcd, lcm, inf, log2, sqrt
from functools import lru_cache
from itertools import combinations, permutations, accumulate

# ─── Fast Input ───────────────────────────────────────────────────────────────
input = sys.stdin.readline  # 10x faster than built-in input()

def ri() -> int:
    return int(input())

def rl() -> List[int]:
    return list(map(int, input().split()))

def rll(n: int) -> List[List[int]]:
    return [rl() for _ in range(n)]


# ─── Common Constants ─────────────────────────────────────────────────────────
MOD = 10**9 + 7
INF = float('inf')


# ─── Fast Power & Inverse ─────────────────────────────────────────────────────
def power(base: int, exp: int, mod: int = MOD) -> int:
    return pow(base, exp, mod)  # Python built-in is fast

def mod_inv(a: int, mod: int = MOD) -> int:
    return pow(a, mod - 2, mod)


# ─── DSU ──────────────────────────────────────────────────────────────────────
class DSU:
    def __init__(self, n: int):
        self.p = list(range(n))
        self.r = [0] * n
    def find(self, x: int) -> int:
        if self.p[x] != x: self.p[x] = self.find(self.p[x])
        return self.p[x]
    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False
        if self.r[rx] < self.r[ry]: rx, ry = ry, rx
        self.p[ry] = rx
        if self.r[rx] == self.r[ry]: self.r[rx] += 1
        return True


# ─── BIT ──────────────────────────────────────────────────────────────────────
class BIT:
    def __init__(self, n: int):
        self.n = n; self.t = [0]*(n+1)
    def update(self, i: int, d: int):
        while i <= self.n: self.t[i] += d; i += i & -i
    def query(self, i: int) -> int:
        s = 0
        while i > 0: s += self.t[i]; i -= i & -i
        return s


# ─── Graph ────────────────────────────────────────────────────────────────────
def build_graph(n: int, edges: List[Tuple[int,int]], directed: bool = False):
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        if not directed: adj[v].append(u)
    return adj


# ─── Main Solution ────────────────────────────────────────────────────────────
def solve():
    """
    Write your solution here.
    Read input, process, print output.

    Example:
    n = ri()
    a = rl()
    print(max(a))
    """
    pass


def main():
    """Entry point. Use T test cases if needed."""
    T = 1
    # T = ri()  # uncomment for multiple test cases
    for _ in range(T):
        solve()


if __name__ == "__main__":
    sys.setrecursionlimit(500_000)
    main()
