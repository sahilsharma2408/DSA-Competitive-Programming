/**
 * C++ Competitive Programming Template
 * Module 22 — CP Contest Strategies
 *
 * Usage: Copy this file for each problem. Customize includes/macros as needed.
 * Compile: g++ -std=c++17 -O2 -o sol contest_template.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Macros ───────────────────────────────────────────────────────────────────
#define ll long long
#define ull unsigned long long
#define pii pair<int,int>
#define pll pair<ll,ll>
#define vi vector<int>
#define vll vector<ll>
#define vvi vector<vi>
#define pb push_back
#define all(x) (x).begin(), (x).end()
#define rall(x) (x).rbegin(), (x).rend()
#define sz(x) (int)(x).size()
#define rep(i,a,b) for(int i=(a);i<(b);++i)
#define f(i,n) rep(i,0,n)

// ─── Constants ────────────────────────────────────────────────────────────────
const ll MOD = 1e9 + 7;
const ll INF = 1e18;
const int MAXN = 2e5 + 5;

// ─── Fast I/O ─────────────────────────────────────────────────────────────────
void fast_io() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
}

// ─── Power ────────────────────────────────────────────────────────────────────
ll power(ll base, ll exp, ll mod = MOD) {
    ll result = 1; base %= mod;
    while (exp > 0) {
        if (exp & 1) result = result * base % mod;
        base = base * base % mod;
        exp >>= 1;
    }
    return result;
}
ll mod_inv(ll a, ll mod = MOD) { return power(a, mod - 2, mod); }

// ─── DSU ──────────────────────────────────────────────────────────────────────
struct DSU {
    vi parent, rank_; int count;
    DSU(int n) : parent(n), rank_(n, 0), count(n) { iota(all(parent), 0); }
    int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
    bool unite(int x, int y) {
        int rx=find(x), ry=find(y);
        if (rx==ry) return false;
        if (rank_[rx]<rank_[ry]) swap(rx,ry);
        parent[ry]=rx;
        if (rank_[rx]==rank_[ry]) rank_[rx]++;
        count--; return true;
    }
    bool connected(int x, int y) { return find(x)==find(y); }
};

// ─── BIT ──────────────────────────────────────────────────────────────────────
struct BIT {
    int n; vll t;
    BIT(int n) : n(n), t(n+1, 0) {}
    void update(int i, ll d) { for(;i<=n;i+=i&-i) t[i]+=d; }
    ll query(int i) { ll s=0; for(;i>0;i-=i&-i) s+=t[i]; return s; }
    ll range(int l, int r) { return query(r)-query(l-1); }
};

// ─── Solve ────────────────────────────────────────────────────────────────────
void solve() {
    // Write your solution here
    int n; cin >> n;
    // ...
    cout << "\n";
}

int main() {
    fast_io();
    int T = 1;
    // cin >> T;  // uncomment for multiple test cases
    while (T--) solve();
    return 0;
}
