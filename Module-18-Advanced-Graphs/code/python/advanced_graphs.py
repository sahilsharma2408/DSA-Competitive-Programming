"""
Advanced Graph Algorithms
Module 18 — Advanced Graphs

Covers: Kruskal's MST, Prim's MST, Bellman-Ford, Floyd-Warshall,
        Kosaraju's SCC, Bridges (Tarjan)
"""

from typing import List, Tuple, Set, Dict
from collections import defaultdict
import heapq


# ─── Minimum Spanning Tree ────────────────────────────────────────────────────

def kruskal_mst(n: int, edges: List[Tuple[int, int, int]]) -> Tuple[int, List]:
    """
    Kruskal's MST using DSU.
    edges: list of (weight, u, v)

    Time:  O(E log E)
    Space: O(V)

    Returns: (total_weight, mst_edges)

    >>> kruskal_mst(4, [(1,0,1),(2,0,2),(3,1,2),(4,1,3),(5,2,3)])
    (7, [(1, 0, 1), (2, 0, 2), (4, 1, 3)])
    """
    # Simple DSU inline
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry: return False
        if rank[rx] < rank[ry]: rx, ry = ry, rx
        parent[ry] = rx
        if rank[rx] == rank[ry]: rank[rx] += 1
        return True

    edges_sorted = sorted(edges)
    mst_edges = []
    total = 0
    for w, u, v in edges_sorted:
        if union(u, v):
            mst_edges.append((w, u, v))
            total += w
            if len(mst_edges) == n - 1:
                break
    return (total, mst_edges)


def prim_mst(n: int, adj: List[List[Tuple[int, int]]]) -> int:
    """
    Prim's MST using min-heap.
    adj[u] = [(v, weight), ...]

    Time:  O((V+E) log V)
    Space: O(V)

    >>> adj = [[(1,1),(2,2)],[(0,1),(2,3),(3,4)],[(0,2),(1,3),(3,5)],[(1,4),(2,5)]]
    >>> prim_mst(4, adj)
    7
    """
    visited = [False] * n
    heap = [(0, 0)]  # (cost, node)
    total = 0
    while heap:
        cost, u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        total += cost
        for v, w in adj[u]:
            if not visited[v]:
                heapq.heappush(heap, (w, v))
    return total


# ─── Bellman-Ford ─────────────────────────────────────────────────────────────

def bellman_ford(
    n: int, edges: List[Tuple[int, int, int]], src: int
) -> Tuple[List[float], bool]:
    """
    Bellman-Ford shortest path (handles negative weights).
    Returns (dist, has_negative_cycle).

    Time:  O(VE)
    Space: O(V)

    >>> dist, neg = bellman_ford(5, [(0,1,6),(0,2,7),(1,2,8),(1,3,-4),(1,4,5),(2,3,9),(2,4,-3),(3,0,2),(4,3,7)], 0)
    >>> dist[1]
    2
    """
    dist = [float('inf')] * n
    dist[src] = 0
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    # Check for negative cycle
    has_neg_cycle = False
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            has_neg_cycle = True
            break
    return dist, has_neg_cycle


# ─── Floyd-Warshall ───────────────────────────────────────────────────────────

def floyd_warshall(dist: List[List[float]]) -> List[List[float]]:
    """
    Floyd-Warshall all-pairs shortest path.
    Modifies dist in-place.
    dist[i][i] = 0, dist[i][j] = edge weight or inf.

    Time:  O(V³)
    Space: O(V²)  (in-place)
    """
    n = len(dist)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


# ─── Bridges (Tarjan) ─────────────────────────────────────────────────────────

def find_bridges(n: int, edges: List[List[int]]) -> List[List[int]]:
    """
    LeetCode 1192 — Critical Connections in a Network (Hard).
    Find all bridges using Tarjan's algorithm.

    disc[u] = discovery time of u
    low[u]  = min discovery time reachable from subtree of u

    An edge (u,v) is a bridge if low[v] > disc[u]

    Time:  O(V + E)
    Space: O(V)

    >>> find_bridges(4, [[0,1],[1,2],[2,0],[1,3]])
    [[1, 3]]
    """
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    disc = [-1] * n
    low = [0] * n
    timer = [0]
    bridges = []

    def dfs(u: int, parent: int) -> None:
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        for v in adj[u]:
            if v == parent:
                continue
            if disc[v] == -1:
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    bridges.append([u, v])
            else:
                low[u] = min(low[u], disc[v])

    for i in range(n):
        if disc[i] == -1:
            dfs(i, -1)
    return bridges


# ─── Kosaraju's SCC ───────────────────────────────────────────────────────────

def kosaraju_scc(n: int, edges: List[Tuple[int, int]]) -> List[List[int]]:
    """
    Kosaraju's algorithm for Strongly Connected Components.

    Steps:
    1. DFS on original graph, record finish order.
    2. Transpose graph.
    3. DFS on transposed graph in reverse finish order.
       Each DFS tree = one SCC.

    Time:  O(V + E)
    Space: O(V + E)
    """
    adj = defaultdict(list)
    radj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        radj[v].append(u)

    visited = [False] * n
    order = []

    def dfs1(u: int) -> None:
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                dfs1(v)
        order.append(u)

    def dfs2(u: int, comp: List[int]) -> None:
        visited[u] = True
        comp.append(u)
        for v in radj[u]:
            if not visited[v]:
                dfs2(v, comp)

    for i in range(n):
        if not visited[i]:
            dfs1(i)

    visited = [False] * n
    sccs = []
    for u in reversed(order):
        if not visited[u]:
            comp: List[int] = []
            dfs2(u, comp)
            sccs.append(comp)
    return sccs


# ─── Max Flow (Edmonds-Karp / BFS-Ford-Fulkerson) ────────────────────────────

def edmonds_karp(
    n: int,
    capacity: List[List[int]],
    source: int,
    sink: int
) -> int:
    """
    Edmonds-Karp Max Flow (BFS-based Ford-Fulkerson).

    Time:  O(VE²)
    Space: O(V²)

    >>> cap = [[0,3,2,0],[0,0,0,2],[0,1,0,3],[0,0,0,0]]
    >>> edmonds_karp(4, cap, 0, 3)
    4
    """
    from collections import deque

    def bfs() -> List[int]:
        """Find augmenting path via BFS. Returns parent array."""
        parent = [-1] * n
        parent[source] = source
        queue = deque([source])
        while queue and parent[sink] == -1:
            u = queue.popleft()
            for v in range(n):
                if parent[v] == -1 and capacity[u][v] > 0:
                    parent[v] = u
                    queue.append(v)
        return parent

    max_flow = 0
    while True:
        parent = bfs()
        if parent[sink] == -1:
            break
        # Find min capacity along the path
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, capacity[u][v])
            v = u
        # Update capacities
        v = sink
        while v != source:
            u = parent[v]
            capacity[u][v] -= path_flow
            capacity[v][u] += path_flow
            v = u
        max_flow += path_flow
    return max_flow


if __name__ == "__main__":
    import doctest
    doctest.testmod()

    w, mst = kruskal_mst(4, [(1,0,1),(2,0,2),(3,1,2),(4,1,3),(5,2,3)])
    assert w == 7

    bridges = find_bridges(4, [[0,1],[1,2],[2,0],[1,3]])
    assert [1,3] in bridges or [3,1] in bridges

    cap = [[0,3,2,0],[0,0,0,2],[0,1,0,3],[0,0,0,0]]
    assert edmonds_karp(4, cap, 0, 3) == 4

    print("All advanced_graphs checks passed.")
