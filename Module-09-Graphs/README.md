# Module 09 — Graphs

**Phase:** Interview Depth | **Estimated Days:** 7

## Key Concepts
- Graph representations: adjacency list, adjacency matrix, edge list
- BFS (shortest path in unweighted graph)
- DFS (connected components, cycle detection)
- Topological Sort (Kahn's BFS + DFS)
- Dijkstra's Algorithm (shortest path, weighted)
- Bellman-Ford (negative weights)
- Multi-source BFS
- Island problems (grid DFS/BFS)

## Time Complexity Table

| Algorithm | Time | Space |
|-----------|------|-------|
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |
| Topological Sort | O(V + E) | O(V) |
| Dijkstra (binary heap) | O((V+E) log V) | O(V) |
| Bellman-Ford | O(VE) | O(V) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 200 | Number of Islands | Medium | DFS/BFS |
| 695 | Max Area of Island | Medium | DFS |
| 133 | Clone Graph | Medium | BFS/DFS |
| 207 | Course Schedule | Medium | Topo Sort |
| 210 | Course Schedule II | Medium | Topo Sort |
| 743 | Network Delay Time | Medium | Dijkstra |
| 787 | Cheapest Flights K Stops | Medium | Bellman-Ford |
| 417 | Pacific Atlantic Water Flow | Medium | Multi-source BFS |
| 130 | Surrounded Regions | Medium | DFS |
| 684 | Redundant Connection | Medium | DSU |
| 1091 | Shortest Path in Binary Matrix | Medium | BFS |

## Resources
- 📹 Striver BFS: https://www.youtube.com/watch?v=-tgVpUgsQ5k
- 📹 NeetCode Graph Playlist: https://www.youtube.com/watch?v=44H3cEC2fFM

## Patterns to Know
```python
# BFS shortest path
from collections import deque
def bfs(graph, start):
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        node, dist = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))

# Topological Sort (Kahn's)
from collections import deque
in_degree = [0] * n
for u, v in edges: in_degree[v] += 1
queue = deque(v for v in range(n) if in_degree[v] == 0)
order = []
while queue:
    u = queue.popleft(); order.append(u)
    for v in graph[u]:
        in_degree[v] -= 1
        if in_degree[v] == 0: queue.append(v)
```
