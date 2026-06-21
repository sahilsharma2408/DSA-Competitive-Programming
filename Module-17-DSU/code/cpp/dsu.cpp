/**
 * Disjoint Set Union (Union-Find)
 * Module 17 — DSU
 *
 * Compile: g++ -std=c++17 -O2 -o dsu dsu.cpp
 */

#include <bits/stdc++.h>
using namespace std;

struct UnionFind {
    vector<int> parent, rank, sz;
    int count;

    UnionFind(int n) : parent(n), rank(n, 0), sz(n, 1), count(n) {
        iota(parent.begin(), parent.end(), 0);
    }

    int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]);
        return parent[x];
    }

    bool unite(int x, int y) {
        int rx = find(x), ry = find(y);
        if (rx == ry) return false;
        if (rank[rx] < rank[ry]) swap(rx, ry);
        parent[ry] = rx;
        sz[rx] += sz[ry];
        if (rank[rx] == rank[ry]) rank[rx]++;
        count--;
        return true;
    }

    bool connected(int x, int y) { return find(x) == find(y); }
};

vector<int> findRedundantConnection(const vector<vector<int>>& edges) {
    UnionFind uf(edges.size() + 1);
    for (auto& e : edges)
        if (!uf.unite(e[0], e[1])) return {e[0], e[1]};
    return {};
}

int countComponents(int n, const vector<vector<int>>& edges) {
    UnionFind uf(n);
    for (auto& e : edges) uf.unite(e[0], e[1]);
    return uf.count;
}

int minCostConnectPoints(const vector<vector<int>>& pts) {
    int n = pts.size();
    vector<tuple<int,int,int>> edges;
    for (int i=0;i<n;++i) for (int j=i+1;j<n;++j) {
        int d = abs(pts[i][0]-pts[j][0]) + abs(pts[i][1]-pts[j][1]);
        edges.push_back({d,i,j});
    }
    sort(edges.begin(), edges.end());
    UnionFind uf(n);
    int cost=0, used=0;
    for (auto [d,u,v] : edges) {
        if (uf.unite(u,v)) { cost+=d; if(++used==n-1) break; }
    }
    return cost;
}

int main() {
    UnionFind uf(5);
    uf.unite(0,1); uf.unite(1,2);
    assert(uf.connected(0,2)==true);
    assert(uf.connected(0,3)==false);
    assert(uf.count==3);

    assert((findRedundantConnection({{1,2},{1,3},{2,3}})==vector<int>{2,3}));
    assert(countComponents(5,{{0,1},{1,2},{3,4}})==2);
    assert(minCostConnectPoints({{0,0},{2,2},{3,10},{5,2},{7,0}})==20);
    cout << "All Module-17 checks passed.\n";
    return 0;
}
