/**
 * Advanced DP: Bitmask DP, Tree DP, Digit DP
 * Module 14 — Advanced DP
 *
 * Compile: g++ -std=c++17 -O2 -o advanced_dp advanced_dp.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── TSP via Bitmask DP ───────────────────────────────────────────────────────
int tsp(const vector<vector<int>>& dist) {
    int n = dist.size();
    const int INF = 1e9;
    vector<vector<int>> dp(1<<n, vector<int>(n, INF));
    dp[1][0] = 0;
    for (int mask=1; mask<(1<<n); ++mask) {
        for (int u=0; u<n; ++u) {
            if (!(mask&(1<<u)) || dp[mask][u]==INF) continue;
            for (int v=0; v<n; ++v) {
                if (mask&(1<<v)) continue;
                int nm=mask|(1<<v);
                dp[nm][v]=min(dp[nm][v], dp[mask][u]+dist[u][v]);
            }
        }
    }
    int full=(1<<n)-1, ans=INF;
    for (int i=1;i<n;++i) if (dp[full][i]!=INF) ans=min(ans,dp[full][i]+dist[i][0]);
    return ans;
}

// ─── SOS DP ───────────────────────────────────────────────────────────────────
vector<long long> sos(vector<long long> dp, int n) {
    for (int i=0;i<n;++i)
        for (int mask=0;mask<(1<<n);++mask)
            if (mask&(1<<i)) dp[mask]+=dp[mask^(1<<i)];
    return dp;
}

// ─── Count Digit One ──────────────────────────────────────────────────────────
int countDigitOne(int n) {
    long long count=0, factor=1;
    while (factor<=n) {
        int lower=n%factor, cur=(n/factor)%10, higher=n/(factor*10);
        if (cur==0) count+=higher*factor;
        else if (cur==1) count+=higher*factor+lower+1;
        else count+=(higher+1)*factor;
        factor*=10;
    }
    return count;
}

int main() {
    vector<vector<int>> dist={{0,10,15,20},{10,0,35,25},{15,35,0,30},{20,25,30,0}};
    assert(tsp(dist)==80);
    assert(countDigitOne(13)==6);
    cout << "All Module-14 checks passed.\n";
    return 0;
}
