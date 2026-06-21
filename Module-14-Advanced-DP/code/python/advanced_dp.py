"""
Advanced DP: Bitmask, Tree DP, Digit DP
Module 14 — Advanced DP
"""

from typing import List
from functools import lru_cache


# ─── Bitmask DP ──────────────────────────────────────────────────────────────

def shortest_path_visiting_all_nodes(graph: List[List[int]]) -> int:
    """
    LeetCode 847 — Shortest Path Visiting All Nodes (Hard).
    BFS with state = (node, visited_mask).

    Time:  O(2ⁿ × n²)
    Space: O(2ⁿ × n)

    >>> shortest_path_visiting_all_nodes([[1,2,3],[0],[0],[0]])
    4
    """
    from collections import deque
    n = len(graph)
    full_mask = (1 << n) - 1
    # Start BFS from every node simultaneously
    queue = deque()
    visited = set()
    for i in range(n):
        state = (i, 1 << i)
        queue.append((i, 1 << i, 0))
        visited.add(state)

    while queue:
        node, mask, dist = queue.popleft()
        if mask == full_mask:
            return dist
        for neighbor in graph[node]:
            new_mask = mask | (1 << neighbor)
            state = (neighbor, new_mask)
            if state not in visited:
                visited.add(state)
                queue.append((neighbor, new_mask, dist + 1))
    return -1


def assignment_problem(cost: List[List[int]]) -> int:
    """
    Hungarian / Bitmask DP: assign n workers to n tasks, minimize total cost.
    dp[mask] = min cost to assign workers for set of tasks in mask.

    Time:  O(n² × 2ⁿ)
    Space: O(2ⁿ)
    """
    n = len(cost)
    INF = float('inf')
    dp = [INF] * (1 << n)
    dp[0] = 0

    for mask in range(1, 1 << n):
        worker = bin(mask).count('1') - 1  # which worker to assign
        for task in range(n):
            if mask & (1 << task):
                prev = mask ^ (1 << task)
                dp[mask] = min(dp[mask], dp[prev] + cost[worker][task])
    return dp[(1 << n) - 1]


# ─── SOS (Sum over Subsets) DP ───────────────────────────────────────────────

def sum_over_subsets(arr: List[int], n: int) -> List[int]:
    """
    SOS DP: dp[mask] = sum of arr[submask] for all submasks of mask.

    Time:  O(n × 2ⁿ)
    Space: O(2ⁿ)
    """
    dp = arr[:]
    for i in range(n):
        for mask in range(1 << n):
            if mask & (1 << i):
                dp[mask] += dp[mask ^ (1 << i)]
    return dp


# ─── Tree DP ─────────────────────────────────────────────────────────────────

def rob_tree(root) -> int:
    """
    LeetCode 337 — House Robber III.
    Tree DP: for each node, return (rob_root, skip_root).

    Time:  O(n)
    Space: O(h)
    """
    def dfs(node):
        if not node:
            return (0, 0)
        left_rob, left_skip = dfs(node.left)
        right_rob, right_skip = dfs(node.right)
        rob = node.val + left_skip + right_skip
        skip = max(left_rob, left_skip) + max(right_rob, right_skip)
        return (rob, skip)

    rob, skip = dfs(root)
    return max(rob, skip)


# ─── Digit DP ────────────────────────────────────────────────────────────────

def count_digit_one(n: int) -> int:
    """
    LeetCode 233 — Number of Digit One.
    Count total number of digit 1 appearing in 1..n.

    Time:  O(log n)
    Space: O(1)

    >>> count_digit_one(13)
    6
    """
    count = 0
    factor = 1
    while factor <= n:
        lower = n % factor
        current = (n // factor) % 10
        higher = n // (factor * 10)
        if current == 0:
            count += higher * factor
        elif current == 1:
            count += higher * factor + lower + 1
        else:
            count += (higher + 1) * factor
        factor *= 10
    return count


def count_numbers_with_unique_digits(n: int) -> int:
    """
    LeetCode 357 — Count Numbers with Unique Digits.
    Count numbers in [0, 10^n) with all unique digits.

    Time:  O(n)
    Space: O(1)

    >>> count_numbers_with_unique_digits(2)
    91
    """
    if n == 0:
        return 1
    result = 10  # 0..9
    choices = 9
    available = 9
    for _ in range(1, min(n, 10)):
        choices *= available
        result += choices
        available -= 1
    return result


# ─── Traveling Salesman (Bitmask DP) ─────────────────────────────────────────

def tsp(dist: List[List[int]]) -> int:
    """
    Traveling Salesman Problem via Bitmask DP.
    Find minimum cost Hamiltonian cycle.

    Time:  O(n² × 2ⁿ)
    Space: O(n × 2ⁿ)

    >>> tsp([[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]])
    80
    """
    n = len(dist)
    INF = float('inf')
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0  # Start at node 0, only node 0 visited

    for mask in range(1, 1 << n):
        for u in range(n):
            if not (mask & (1 << u)):
                continue
            if dp[mask][u] == INF:
                continue
            for v in range(n):
                if mask & (1 << v):
                    continue
                new_mask = mask | (1 << v)
                dp[new_mask][v] = min(dp[new_mask][v], dp[mask][u] + dist[u][v])

    full = (1 << n) - 1
    return min(dp[full][i] + dist[i][0] for i in range(1, n))


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert shortest_path_visiting_all_nodes([[1,2,3],[0],[0],[0]]) == 4
    assert count_digit_one(13) == 6
    assert tsp([[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]) == 80
    print("All advanced_dp checks passed.")
