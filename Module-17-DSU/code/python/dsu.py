"""
Disjoint Set Union (Union-Find)
Module 17 — DSU

Covers: UnionFind with rank+path compression, applications
"""

from typing import List


class UnionFind:
    """
    Disjoint Set Union with Union by Rank and Path Compression.

    Time per operation: O(α(n)) amortized  (practically O(1))
    Space: O(n)
    """

    def __init__(self, n: int):
        self.parent: List[int] = list(range(n))
        self.rank: List[int] = [0] * n
        self.size: List[int] = [1] * n
        self.count: int = n  # number of connected components

    def find(self, x: int) -> int:
        """
        Find root of x with path compression.
        Flattens the tree for all nodes on the path.

        Time: O(α(n)) amortized
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Union two components by rank.
        Returns True if x and y were in different components.

        Time: O(α(n)) amortized
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # already connected

        # Union by rank: attach smaller tree under larger
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        """Check if x and y are in the same component."""
        return self.find(x) == self.find(y)

    def component_size(self, x: int) -> int:
        """Return size of the component containing x."""
        return self.size[self.find(x)]


# ─── LeetCode Applications ───────────────────────────────────────────────────

def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    """
    LeetCode 684 — Redundant Connection.
    Find the edge that creates a cycle in an undirected graph.

    Time:  O(n α(n))
    Space: O(n)

    >>> find_redundant_connection([[1,2],[1,3],[2,3]])
    [2, 3]
    """
    uf = UnionFind(len(edges) + 1)
    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]
    return []


def count_components(n: int, edges: List[List[int]]) -> int:
    """
    LeetCode 323 — Number of Connected Components in an Undirected Graph.

    Time:  O(n + e × α(n))
    Space: O(n)

    >>> count_components(5, [[0,1],[1,2],[3,4]])
    2
    """
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.count


def accounts_merge(accounts: List[List[str]]) -> List[List[str]]:
    """
    LeetCode 721 — Accounts Merge.
    Merge accounts that share at least one email.

    Time:  O(n × k × α(n))  k = avg emails per account
    Space: O(n × k)

    """
    from collections import defaultdict

    email_to_id: dict[str, int] = {}
    email_to_name: dict[str, str] = {}
    uf = UnionFind(len(accounts) * 10)  # generous bound

    idx = 0
    for account in accounts:
        name = account[0]
        first_email = None
        for email in account[1:]:
            if email not in email_to_id:
                email_to_id[email] = idx
                email_to_name[email] = name
                idx += 1
            if first_email is None:
                first_email = email
            else:
                uf.union(email_to_id[first_email], email_to_id[email])

    # Group emails by root
    root_to_emails: dict[int, List[str]] = defaultdict(list)
    for email, i in email_to_id.items():
        root_to_emails[uf.find(i)].append(email)

    result = []
    for root, emails in root_to_emails.items():
        emails.sort()
        name = email_to_name[emails[0]]
        result.append([name] + emails)
    return result


def min_cost_connect_points(points: List[List[int]]) -> int:
    """
    LeetCode 1584 — Min Cost to Connect All Points.
    Minimum Spanning Tree using Kruskal's + DSU.

    Time:  O(n² log n)
    Space: O(n²)

    >>> min_cost_connect_points([[0,0],[2,2],[3,10],[5,2],[7,0]])
    20
    """
    import heapq
    n = len(points)

    # Build all edges
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            dist = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
            edges.append((dist, i, j))

    edges.sort()
    uf = UnionFind(n)
    total_cost = 0
    edges_used = 0

    for cost, u, v in edges:
        if uf.union(u, v):
            total_cost += cost
            edges_used += 1
            if edges_used == n - 1:
                break
    return total_cost


if __name__ == "__main__":
    import doctest
    doctest.testmod()

    uf = UnionFind(5)
    uf.union(0, 1); uf.union(1, 2)
    assert uf.connected(0, 2) == True
    assert uf.connected(0, 3) == False
    assert uf.count == 3

    assert find_redundant_connection([[1,2],[1,3],[2,3]]) == [2,3]
    assert count_components(5, [[0,1],[1,2],[3,4]]) == 2
    assert min_cost_connect_points([[0,0],[2,2],[3,10],[5,2],[7,0]]) == 20
    print("All DSU checks passed.")
