/**
 * DP II — 2D DP, Knapsack, State Machine, Interval DP
 * Module 13 — DP II
 *
 * Compile: g++ -std=c++17 -O2 -o dp_2d dp_2d.cpp
 */

#include <bits/stdc++.h>
using namespace std;

int uniquePaths(int m, int n) {
    vector<int> dp(n, 1);
    for (int i=1;i<m;++i) for (int j=1;j<n;++j) dp[j]+=dp[j-1];
    return dp[n-1];
}

bool canPartition(const vector<int>& nums) {
    int total=accumulate(nums.begin(),nums.end(),0);
    if (total%2) return false;
    int target=total/2;
    vector<bool> dp(target+1,false);
    dp[0]=true;
    for (int n:nums) for (int t=target;t>=n;--t) dp[t]=dp[t]||dp[t-n];
    return dp[target];
}

int maxProfitIII(const vector<int>& prices) {
    int buy1=INT_MIN,sell1=0,buy2=INT_MIN,sell2=0;
    for (int p:prices) {
        buy1=max(buy1,-p);
        sell1=max(sell1,buy1+p);
        buy2=max(buy2,sell1-p);
        sell2=max(sell2,buy2+p);
    }
    return sell2;
}

int longestPalinSubseq(const string& s) {
    int n=s.size();
    vector<vector<int>> dp(n,vector<int>(n,0));
    for (int i=0;i<n;++i) dp[i][i]=1;
    for (int len=2;len<=n;++len) for (int i=0;i<=n-len;++i) {
        int j=i+len-1;
        if (s[i]==s[j]) dp[i][j]=dp[i+1][j-1]+2;
        else dp[i][j]=max(dp[i+1][j],dp[i][j-1]);
    }
    return dp[0][n-1];
}

int maxCoins(vector<int> nums) {
    nums.insert(nums.begin(),1); nums.push_back(1);
    int n=nums.size();
    vector<vector<int>> dp(n,vector<int>(n,0));
    for (int len=2;len<n;++len) for (int left=0;left<n-len;++left) {
        int right=left+len;
        for (int k=left+1;k<right;++k)
            dp[left][right]=max(dp[left][right],nums[left]*nums[k]*nums[right]+dp[left][k]+dp[k][right]);
    }
    return dp[0][n-1];
}

int main() {
    assert(uniquePaths(3,7)==28);
    assert(canPartition({1,5,11,5})==true);
    assert(maxProfitIII({3,3,5,0,0,3,1,4})==6);
    assert(longestPalinSubseq("bbbab")==4);
    assert(maxCoins({3,1,5,8})==167);
    cout << "All Module-13 checks passed.\n";
    return 0;
}
