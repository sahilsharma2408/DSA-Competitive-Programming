/**
 * Advanced Graph Algorithms
 * Module 18 — Advanced Graphs
 *
 * Compile: g++ -std=c++17 -O2 -o advanced_graphs advanced_graphs.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Kruskal's MST ────────────────────────────────────────────────────────────
struct DSU { vector<int> p,r; DSU(int n):p(n),r(n,0){iota(p.begin(),p.end(),0);}
    int find(int x){return p[x]==x?x:p[x]=find(p[x]);}
    bool unite(int x,int y){int rx=find(x),ry=find(y);if(rx==ry)return false;
        if(r[rx]<r[ry])swap(rx,ry);p[ry]=rx;if(r[rx]==r[ry])r[rx]++;return true;}};

int kruskal(int n, vector<tuple<int,int,int>> edges) {
    sort(edges.begin(), edges.end());
    DSU dsu(n); int cost=0, cnt=0;
    for (auto [w,u,v]:edges) if(dsu.unite(u,v)){cost+=w;if(++cnt==n-1)break;}
    return cost;
}

// ─── Bellman-Ford ─────────────────────────────────────────────────────────────
vector<long long> bellmanFord(int n, const vector<tuple<int,int,int>>& edges, int src) {
    vector<long long> dist(n, LLONG_MAX);
    dist[src]=0;
    for (int i=0;i<n-1;++i) for (auto [u,v,w]:edges)
        if (dist[u]!=LLONG_MAX && dist[u]+w<dist[v]) dist[v]=dist[u]+w;
    return dist;
}

// ─── Floyd-Warshall ───────────────────────────────────────────────────────────
void floydWarshall(vector<vector<long long>>& dist) {
    int n=dist.size();
    for (int k=0;k<n;++k) for (int i=0;i<n;++i) for (int j=0;j<n;++j)
        if (dist[i][k]!=LLONG_MAX && dist[k][j]!=LLONG_MAX)
            dist[i][j]=min(dist[i][j],dist[i][k]+dist[k][j]);
}

// ─── Bridges (Tarjan) ─────────────────────────────────────────────────────────
vector<vector<int>> findBridges(int n, const vector<vector<int>>& edges) {
    vector<vector<int>> adj(n);
    for (auto& e:edges){adj[e[0]].push_back(e[1]);adj[e[1]].push_back(e[0]);}
    vector<int> disc(n,-1),low(n,0);
    int timer=0;
    vector<vector<int>> bridges;
    function<void(int,int)> dfs=[&](int u,int par){
        disc[u]=low[u]=timer++;
        for (int v:adj[u]){
            if (v==par) continue;
            if (disc[v]==-1){
                dfs(v,u); low[u]=min(low[u],low[v]);
                if (low[v]>disc[u]) bridges.push_back({u,v});
            } else low[u]=min(low[u],disc[v]);
        }
    };
    for (int i=0;i<n;++i) if(disc[i]==-1) dfs(i,-1);
    return bridges;
}

int main() {
    assert(kruskal(4,{{1,0,1},{2,0,2},{3,1,2},{4,1,3},{5,2,3}})==7);
    auto br=findBridges(4,{{0,1},{1,2},{2,0},{1,3}});
    assert(br.size()==1);
    cout << "All Module-18 checks passed.\n";
    return 0;
}
