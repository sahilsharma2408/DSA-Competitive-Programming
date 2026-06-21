/**
 * Greedy Algorithm Patterns
 * Module 11 — Greedy
 *
 * Compile: g++ -std=c++17 -O2 -o greedy greedy.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Merge Intervals ──────────────────────────────────────────────────────────
vector<vector<int>> merge(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> merged = {intervals[0]};
    for (auto& iv : intervals) {
        if (iv[0] <= merged.back()[1])
            merged.back()[1] = max(merged.back()[1], iv[1]);
        else merged.push_back(iv);
    }
    return merged;
}

// ─── Non-overlapping Intervals ────────────────────────────────────────────────
int eraseOverlapIntervals(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end(), [](auto& a, auto& b){ return a[1] < b[1]; });
    int end = intervals[0][1], count = 0;
    for (int i = 1; i < (int)intervals.size(); ++i) {
        if (intervals[i][0] < end) count++;
        else end = intervals[i][1];
    }
    return count;
}

// ─── Jump Game ────────────────────────────────────────────────────────────────
bool canJump(const vector<int>& nums) {
    int maxReach = 0;
    for (int i = 0; i < (int)nums.size(); ++i) {
        if (i > maxReach) return false;
        maxReach = max(maxReach, i + nums[i]);
    }
    return true;
}

// ─── Jump Game II ─────────────────────────────────────────────────────────────
int jump(const vector<int>& nums) {
    int jumps = 0, curEnd = 0, farthest = 0;
    for (int i = 0; i < (int)nums.size() - 1; ++i) {
        farthest = max(farthest, i + nums[i]);
        if (i == curEnd) { jumps++; curEnd = farthest; }
    }
    return jumps;
}

// ─── Gas Station ──────────────────────────────────────────────────────────────
int canCompleteCircuit(const vector<int>& gas, const vector<int>& cost) {
    int total = 0, tank = 0, start = 0;
    for (int i = 0; i < (int)gas.size(); ++i) {
        int diff = gas[i] - cost[i];
        total += diff; tank += diff;
        if (tank < 0) { tank = 0; start = i + 1; }
    }
    return total >= 0 ? start : -1;
}

// ─── Partition Labels ─────────────────────────────────────────────────────────
vector<int> partitionLabels(const string& s) {
    unordered_map<char,int> last;
    for (int i = 0; i < (int)s.size(); ++i) last[s[i]] = i;
    vector<int> res;
    int start = 0, end = 0;
    for (int i = 0; i < (int)s.size(); ++i) {
        end = max(end, last[s[i]]);
        if (i == end) { res.push_back(end - start + 1); start = i + 1; }
    }
    return res;
}

int main() {
    vector<vector<int>> ivs = {{1,3},{2,6},{8,10},{15,18}};
    auto merged = merge(ivs);
    assert(merged.size() == 3);

    assert(canJump({2,3,1,1,4}) == true);
    assert(canJump({3,2,1,0,4}) == false);
    assert(jump({2,3,1,1,4}) == 2);
    assert(canCompleteCircuit({1,2,3,4,5},{3,4,5,1,2}) == 3);
    assert((partitionLabels("ababcbacadefegdehijhklij") == vector<int>{9,7,8}));
    cout << "All Module-11 checks passed.\n";
    return 0;
}
