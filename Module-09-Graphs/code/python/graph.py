"""
Graph Algorithms
Module 09 — Graphs

Covers: BFS, DFS, Topological Sort, Dijkstra, Bellman-Ford
"""

from typing import List, Dict, Set, Tuple, Optional
from collections import deque, defaultdict
import heapq


# ─── Graph Class ─────────────────────────────────────────────────────────────

class Graph:
    """Adjacency list graph (unweighted, directed)."""

    def __init__(self, n: int):
        self.n = n
        self.adj: List[List[int]] = [[] for _ in range(n)]

    def add_edge(self, u: int, v: int) -> None:
        self.adj[u].append(v)

    def add_undirected_edge(self, u: int, v: int) -> None:
        self.adj[u].append(v)
        self.adj[v].append(u)

    # ─── BFS ─────────────────────────────────────────────────────────────────

    def bfs(self, start: int) -> List[int]:
        """
        BFS traversal from start node.

        Time:  O(V + E)
        Space: O(V)
        """
        visited = [False] * self.n
        visited[start] = True
        order = []
        queue = deque([start])
        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbor in self.adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
        return order

    def bfs_shortest_path(self, start: int, end: int) -> int:
        """
        Shortest path distance (unweighted) from start to end.
        Returns -1 if unreachable.

        Time:  O(V + E)
        Space: O(V)
        """
        visited = {start}
        queue = deque([(start, 0)])
        while queue:
            node, dist = queue.popleft()
            if node == end:
                return dist
            for neighbor in self.adj[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))
        return -1

    # ─── DFS ─────────────────────────────────────────────────────────────────

    def dfs(self, start: int) -> List[int]:
        """
        DFS traversal from start node (iterative).

        Time:  O(V + E)
        Space: O(V)
        """
        visited = set()
        order = []
        stack = [start]
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            order.append(node)
            for neighbor in reversed(self.adj[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
        return order

    def count_components(self) -> int:
        """
        Count connected components.

        Time:  O(V + E)
        Space: O(V)
        """
        visited = set()
        count = 0
        for node in range(self.n):
            if node not in visited:
                count += 1
                # BFS from this node
                queue = deque([node])
                visited.add(node)
                while queue:
                    cur = queue.popleft()
                    for neighbor in self.adj[cur]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)
        return count

    # ─── Topological Sort ────────────────────────────────────────────────────

    def topological_sort_kahn(self) -> List[int]:
        """
        Kahn's Algorithm (BFS-based topological sort).
        Returns empty list if cycle exists.

        Time:  O(V + E)
        Space: O(V)
        """
        in_degree = [0] * self.n
        for u in range(self.n):
            for v in self.adj[u]:
                in_degree[v] += 1

        queue = deque(i for i in range(self.n) if in_degree[i] == 0)
        order = []
        while queue:
            u = queue.popleft()
            order.append(u)
            for v in self.adj[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    queue.append(v)
        return order if len(order) == self.n else []  # empty = cycle

    def topological_sort_dfs(self) -> List[int]:
        """
        DFS-based topological sort.

        Time:  O(V + E)
        Space: O(V)
        """
        UNVISITED, VISITING, VISITED = 0, 1, 2
        state = [UNVISITED] * self.n
        order = []
        has_cycle = [False]

        def dfs(u: int) -> None:
            if has_cycle[0]:
                return
            state[u] = VISITING
            for v in self.adj[u]:
                if state[v] == VISITING:
                    has_cycle[0] = True
                    return
                if state[v] == UNVISITED:
                    dfs(v)
            state[u] = VISITED
            order.append(u)

        for u in range(self.n):
            if state[u] == UNVISITED:
                dfs(u)

        if has_cycle[0]:
            return []
        return order[::-1]

    def has_cycle_directed(self) -> bool:
        """Detect cycle in directed graph using DFS coloring."""
        return len(self.topological_sort_kahn()) == 0


# ─── Dijkstra's Algorithm ────────────────────────────────────────────────────

def dijkstra(
    graph: List[List[Tuple[int, int]]],  # adj[u] = [(v, weight), ...]
    start: int,
    n: int
) -> List[float]:
    """
    Dijkstra's shortest path from start to all nodes.
    Returns dist array; dist[i] = min distance from start to i.

    Time:  O((V + E) log V)
    Space: O(V)
    """
    dist = [float('inf')] * n
    dist[start] = 0
    heap = [(0, start)]  # (distance, node)

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # stale entry
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))
    return dist


# ─── LeetCode Problems ────────────────────────────────────────────────────────

def num_islands(grid: List[List[str]]) -> int:
    """
    LeetCode 200 — Number of Islands.
    DFS to mark visited land cells.

    Time:  O(m x n)
    Space: O(m x n)  call stack

    >>> num_islands([["1","1","0"],["0","1","0"],["0","0","1"]])
    2
    """
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'  # mark visited
        dfs(r+1, c); dfs(r-1, c); dfs(r, c+1); dfs(r, c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    return count


def can_finish(numCourses: int, prerequisites: List[List[int]]) -> bool:
    """
    LeetCode 207 — Course Schedule.
    Can finish all courses? = Is the DAG acyclic?

    Time:  O(V + E)
    Space: O(V + E)

    >>> can_finish(2, [[1,0]])
    True
    >>> can_finish(2, [[1,0],[0,1]])
    False
    """
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # 0=unvisited, 1=visiting, 2=done
    state = [0] * numCourses

    def dfs(u: int) -> bool:
        if state[u] == 1: return False  # cycle
        if state[u] == 2: return True
        state[u] = 1
        for v in graph[u]:
            if not dfs(v): return False
        state[u] = 2
        return True

    return all(dfs(u) for u in range(numCourses) if state[u] == 0)


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """
    LeetCode 743 — Network Delay Time.
    Dijkstra from source k; max of all shortest distances.

    Time:  O((V + E) log V)
    Space: O(V + E)

    >>> network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2)
    2
    """
    graph: List[List[Tuple[int, int]]] = [[] for _ in range(n + 1)]
    for u, v, w in times:
        graph[u].append((v, w))

    dist = dijkstra(graph, k, n + 1)
    max_dist = max(dist[1:])
    return max_dist if max_dist < float('inf') else -1


if __name__ == "__main__":
    import doctest
    doctest.testmod()

    # Graph tests
    g = Graph(6)
    for u, v in [(5,2),(5,0),(4,0),(4,1),(2,3),(3,1)]:
        g.add_edge(u, v)
    topo = g.topological_sort_kahn()
    assert len(topo) == 6

    assert can_finish(2, [[1,0]]) == True
    assert can_finish(2, [[1,0],[0,1]]) == False
    assert network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2) == 2
    print("All graph checks passed.")
