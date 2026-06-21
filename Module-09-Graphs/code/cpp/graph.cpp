/**
 * Graph Algorithms: BFS, DFS, Topological Sort, Dijkstra
 * Module 09 — Graphs
 *
 * Compile: g++ -std=c++17 -O2 -o graph graph.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── BFS ──────────────────────────────────────────────────────────────────────
vector<int> bfs(const vector<vector<int>>& adj, int start, int n) {
    // Time: O(V+E)  Space: O(V)
    vector<bool> vis(n, false);
    vis[start] = true;
    queue<int> q; q.push(start);
    vector<int> order;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        order.push_back(u);
        for (int v : adj[u]) if (!vis[v]) { vis[v]=true; q.push(v); }
    }
    return order;
}

// ─── Topological Sort (Kahn's) ───────────────────────────────────────────────
vector<int> topoSort(const vector<vector<int>>& adj, int n) {
    // Time: O(V+E)  Space: O(V)
    vector<int> in_deg(n, 0);
    for (int u = 0; u < n; ++u)
        for (int v : adj[u]) in_deg[v]++;
    queue<int> q;
    for (int i = 0; i < n; ++i) if (in_deg[i] == 0) q.push(i);
    vector<int> order;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        order.push_back(u);
        for (int v : adj[u]) if (--in_deg[v] == 0) q.push(v);
    }
    return (int)order.size() == n ? order : vector<int>{};
}

// ─── Dijkstra ────────────────────────────────────────────────────────────────
vector<long long> dijkstra(const vector<vector<pair<int,int>>>& adj, int src, int n) {
    // Time: O((V+E) log V)  Space: O(V)
    vector<long long> dist(n, LLONG_MAX);
    priority_queue<pair<long long,int>, vector<pair<long long,int>>, greater<>> pq;
    dist[src] = 0; pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (d > dist[u]) continue;
        for (auto [v, w] : adj[u]) {
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                pq.push({dist[v], v});
            }
        }
    }
    return dist;
}

// ─── Number of Islands ────────────────────────────────────────────────────────
int numIslands(vector<vector<char>>& grid) {
    int rows = grid.size(), cols = grid[0].size(), count = 0;
    function<void(int,int)> dfs = [&](int r, int c) {
        if (r<0||r>=rows||c<0||c>=cols||grid[r][c]!='1') return;
        grid[r][c]='0';
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1);
    };
    for (int r=0;r<rows;++r)
        for (int c=0;c<cols;++c)
            if (grid[r][c]=='1') { dfs(r,c); count++; }
    return count;
}

// ─── Course Schedule ──────────────────────────────────────────────────────────
bool canFinish(int n, const vector<vector<int>>& prereqs) {
    vector<vector<int>> adj(n);
    for (auto& p : prereqs) adj[p[1]].push_back(p[0]);
    return (int)topoSort(adj, n).size() == n;
}

// ─── Network Delay Time ───────────────────────────────────────────────────────
int networkDelayTime(const vector<vector<int>>& times, int n, int k) {
    vector<vector<pair<int,int>>> adj(n+1);
    for (auto& t : times) adj[t[0]].push_back({t[1], t[2]});
    auto dist = dijkstra(adj, k, n+1);
    long long mx = *max_element(dist.begin()+1, dist.end());
    return mx == LLONG_MAX ? -1 : (int)mx;
}

int main() {
    // Topological sort test
    vector<vector<int>> adj(6);
    for (auto [u,v] : vector<pair<int,int>>{{5,2},{5,0},{4,0},{4,1},{2,3},{3,1}})
        adj[u].push_back(v);
    assert(topoSort(adj, 6).size() == 6);

    assert(canFinish(2, {{1,0}}) == true);
    assert(canFinish(2, {{1,0},{0,1}}) == false);
    assert(networkDelayTime({{2,1,1},{2,3,1},{3,4,1}}, 4, 2) == 2);
    cout << "All Module-09 checks passed.\n";
    return 0;
}
