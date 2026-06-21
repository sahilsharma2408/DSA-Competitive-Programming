# Module 18 — Advanced Graphs

**Phase:** Competitive Programming | **Estimated Days:** 6

## Key Concepts
- Minimum Spanning Tree: Kruskal's (DSU) and Prim's (Min-Heap)
- Strongly Connected Components: Kosaraju's and Tarjan's
- Max Flow: Ford-Fulkerson, Edmonds-Karp
- Bridges and Articulation Points (Tarjan)
- Bellman-Ford (negative cycles)
- Floyd-Warshall (all-pairs shortest path)

## Time Complexity Table

| Algorithm | Time | Space |
|-----------|------|-------|
| Kruskal's MST | O(E log E) | O(V) |
| Prim's MST | O((V+E) log V) | O(V) |
| Kosaraju's SCC | O(V + E) | O(V) |
| Tarjan's SCC | O(V + E) | O(V) |
| Bellman-Ford | O(VE) | O(V) |
| Floyd-Warshall | O(V³) | O(V²) |
| Edmonds-Karp | O(VE²) | O(V+E) |

## LeetCode / CF Problems
| Problem | Difficulty | Pattern |
|---------|------------|---------|
| 1584 Min Cost Connect All Points | Medium | Kruskal/Prim |
| 1489 Find Critical Edges | Hard | Bridges |
| 1192 Critical Connections | Hard | Bridges/Articulation |
| CSES — Strongly Connected Components | N/A | Kosaraju |
| CSES — Max Flow | N/A | Edmonds-Karp |

## Resources
- 📹 William Fiset Kruskal: https://www.youtube.com/watch?v=XFhW6vhvC64
- 📹 William Fiset Max Flow: https://www.youtube.com/watch?v=LdOnanfc5TM
- 📹 William Fiset SCC: https://www.youtube.com/watch?v=TyWtx7q2D7Y
