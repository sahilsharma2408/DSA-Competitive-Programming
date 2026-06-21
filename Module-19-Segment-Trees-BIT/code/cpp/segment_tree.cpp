/**
 * Segment Tree and Fenwick Tree (BIT)
 * Module 19 — Segment Trees & BIT
 *
 * Compile: g++ -std=c++17 -O2 -o segment_tree segment_tree.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Segment Tree with Lazy Propagation ──────────────────────────────────────
struct SegTree {
    int n;
    vector<long long> tree, lazy;

    SegTree(const vector<int>& a) : n(a.size()), tree(4*a.size()), lazy(4*a.size(),0) {
        build(a, 0, 0, n-1);
    }
    void build(const vector<int>& a, int node, int s, int e) {
        if (s==e){tree[node]=a[s];return;}
        int m=(s+e)/2;
        build(a,2*node+1,s,m); build(a,2*node+2,m+1,e);
        tree[node]=tree[2*node+1]+tree[2*node+2];
    }
    void push(int node, int s, int e) {
        if (!lazy[node]) return;
        int m=(s+e)/2;
        tree[2*node+1]+=lazy[node]*(m-s+1); lazy[2*node+1]+=lazy[node];
        tree[2*node+2]+=lazy[node]*(e-m);   lazy[2*node+2]+=lazy[node];
        lazy[node]=0;
    }
    void update(int node, int s, int e, int l, int r, long long v) {
        if (r<s||e<l) return;
        if (l<=s&&e<=r){tree[node]+=v*(e-s+1);lazy[node]+=v;return;}
        push(node,s,e); int m=(s+e)/2;
        update(2*node+1,s,m,l,r,v); update(2*node+2,m+1,e,l,r,v);
        tree[node]=tree[2*node+1]+tree[2*node+2];
    }
    long long query(int node, int s, int e, int l, int r) {
        if (r<s||e<l) return 0;
        if (l<=s&&e<=r) return tree[node];
        push(node,s,e); int m=(s+e)/2;
        return query(2*node+1,s,m,l,r)+query(2*node+2,m+1,e,l,r);
    }
    void update(int l, int r, long long v) { update(0,0,n-1,l,r,v); }
    long long query(int l, int r) { return query(0,0,n-1,l,r); }
};

// ─── Fenwick Tree (BIT) ───────────────────────────────────────────────────────
struct BIT {
    int n; vector<long long> t;
    BIT(int n) : n(n), t(n+1,0) {}
    void update(int i, long long d) { for(;i<=n;i+=i&-i) t[i]+=d; }
    long long query(int i) { long long s=0; for(;i>0;i-=i&-i) s+=t[i]; return s; }
    long long range(int l, int r) { return query(r)-query(l-1); }
};

int main() {
    SegTree st({1,3,5,7,9,11});
    assert(st.query(0,2)==9);
    assert(st.query(2,5)==32);

    BIT bit(5);
    for (int i=1;i<=5;++i) bit.update(i,i);
    assert(bit.range(1,3)==6);
    bit.update(2,5);
    assert(bit.range(1,3)==11);

    cout << "All Module-19 checks passed.\n";
    return 0;
}
