/**
 * Bit Manipulation Patterns
 * Module 16 — Bit Manipulation
 *
 * Compile: g++ -std=c++17 -O2 -o bit_manipulation bit_manipulation.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Basic Tricks ─────────────────────────────────────────────────────────────
bool isPowerOfTwo(int n) { return n > 0 && (n & (n-1)) == 0; }
int countSetBits(int n) { int c=0; while(n){n&=n-1;c++;} return c; }

// ─── Single Number ────────────────────────────────────────────────────────────
int singleNumber(const vector<int>& nums) {
    int res=0; for (int n:nums) res^=n; return res;
}

// ─── Single Number II ─────────────────────────────────────────────────────────
int singleNumberII(const vector<int>& nums) {
    int ones=0,twos=0;
    for (int n:nums) { ones=(ones^n)&~twos; twos=(twos^n)&~ones; }
    return ones;
}

// ─── Missing Number ───────────────────────────────────────────────────────────
int missingNumber(const vector<int>& nums) {
    int res=nums.size();
    for (int i=0;i<(int)nums.size();++i) res^=i^nums[i];
    return res;
}

// ─── Counting Bits ────────────────────────────────────────────────────────────
vector<int> countBits(int n) {
    vector<int> dp(n+1,0);
    for (int i=1;i<=n;++i) dp[i]=dp[i>>1]+(i&1);
    return dp;
}

// ─── Reverse Bits ─────────────────────────────────────────────────────────────
uint32_t reverseBits(uint32_t n) {
    uint32_t res=0;
    for (int i=0;i<32;++i) { res=(res<<1)|(n&1); n>>=1; }
    return res;
}

int main() {
    assert(isPowerOfTwo(16)==true);
    assert(isPowerOfTwo(18)==false);
    assert(countSetBits(13)==3);
    assert(singleNumber({4,1,2,1,2})==4);
    assert(singleNumberII({2,2,3,2})==3);
    assert(missingNumber({3,0,1})==2);
    assert((countBits(5)==vector<int>{0,1,1,2,1,2}));
    cout << "All Module-16 checks passed.\n";
    return 0;
}
