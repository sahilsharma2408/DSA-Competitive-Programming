/**
 * Dynamic Programming I — 1D DP, LIS, String DP
 * Module 12 — DP I
 *
 * Compile: g++ -std=c++17 -O2 -o dp_1d dp_1d.cpp
 */

#include <bits/stdc++.h>
using namespace std;

int climbStairs(int n) {
    if (n <= 2) return n;
    int a = 1, b = 2;
    for (int i = 3; i <= n; ++i) { int c = a+b; a=b; b=c; }
    return b;
}

int houseRobber(const vector<int>& nums) {
    int p2=0, p1=0;
    for (int n : nums) { int cur=max(p1,p2+n); p2=p1; p1=cur; }
    return p1;
}

int houseRobberII(const vector<int>& nums) {
    if (nums.size()==1) return nums[0];
    auto rob = [&](int lo, int hi) {
        int p2=0, p1=0;
        for (int i=lo; i<=hi; ++i) { int c=max(p1,p2+nums[i]); p2=p1; p1=c; }
        return p1;
    };
    return max(rob(0, nums.size()-2), rob(1, nums.size()-1));
}

// LIS O(n log n)
int lengthOfLIS(const vector<int>& nums) {
    vector<int> tails;
    for (int n : nums) {
        auto it = lower_bound(tails.begin(), tails.end(), n);
        if (it == tails.end()) tails.push_back(n);
        else *it = n;
    }
    return tails.size();
}

// LCS
int longestCommonSubsequence(const string& t1, const string& t2) {
    int m=t1.size(), n=t2.size();
    vector<vector<int>> dp(m+1, vector<int>(n+1,0));
    for (int i=1;i<=m;++i) for (int j=1;j<=n;++j) {
        if (t1[i-1]==t2[j-1]) dp[i][j]=dp[i-1][j-1]+1;
        else dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
    }
    return dp[m][n];
}

// Edit Distance
int minDistance(const string& w1, const string& w2) {
    int m=w1.size(), n=w2.size();
    vector<vector<int>> dp(m+1, vector<int>(n+1,0));
    for (int i=0;i<=m;++i) dp[i][0]=i;
    for (int j=0;j<=n;++j) dp[0][j]=j;
    for (int i=1;i<=m;++i) for (int j=1;j<=n;++j) {
        if (w1[i-1]==w2[j-1]) dp[i][j]=dp[i-1][j-1];
        else dp[i][j]=1+min({dp[i-1][j],dp[i][j-1],dp[i-1][j-1]});
    }
    return dp[m][n];
}

// Coin Change
int coinChange(const vector<int>& coins, int amount) {
    vector<int> dp(amount+1, INT_MAX);
    dp[0]=0;
    for (int a=1;a<=amount;++a) for (int c : coins)
        if (c<=a && dp[a-c]!=INT_MAX) dp[a]=min(dp[a],dp[a-c]+1);
    return dp[amount]==INT_MAX ? -1 : dp[amount];
}

int main() {
    assert(climbStairs(5)==8);
    assert(houseRobber({2,7,9,3,1})==12);
    assert(houseRobberII({2,3,2})==3);
    assert(lengthOfLIS({10,9,2,5,3,7,101,18})==4);
    assert(longestCommonSubsequence("abcde","ace")==3);
    assert(minDistance("horse","ros")==3);
    assert(coinChange({1,5,11},15)==3);
    cout << "All Module-12 checks passed.\n";
    return 0;
}
