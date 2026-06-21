/**
 * Hashing Patterns
 * Module 03 — Hashing
 *
 * Compile: g++ -std=c++17 -O2 -o hashing hashing.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Group Anagrams ───────────────────────────────────────────────────────────
vector<vector<string>> groupAnagrams(vector<string>& strs) {
    // Time: O(n * k log k)  Space: O(n*k)
    unordered_map<string, vector<string>> groups;
    for (auto& s : strs) {
        string key = s;
        sort(key.begin(), key.end());
        groups[key].push_back(s);
    }
    vector<vector<string>> result;
    for (auto& [k, v] : groups) result.push_back(v);
    return result;
}

// ─── Longest Consecutive Sequence ────────────────────────────────────────────
int longestConsecutive(const vector<int>& nums) {
    // Time: O(n)  Space: O(n)
    unordered_set<int> numSet(nums.begin(), nums.end());
    int best = 0;
    for (int num : numSet) {
        if (!numSet.count(num - 1)) {
            int length = 1;
            while (numSet.count(num + length)) length++;
            best = max(best, length);
        }
    }
    return best;
}

// ─── HashMap from scratch (chaining) ─────────────────────────────────────────
class MyHashMap {
    static const int CAP = 1009; // prime
    vector<pair<int,int>> buckets[CAP];
    int h(int k) { return k % CAP; }
public:
    void put(int key, int val) {
        auto& b = buckets[h(key)];
        for (auto& [k,v] : b) if (k == key) { v = val; return; }
        b.push_back({key, val});
    }
    int get(int key) {
        for (auto& [k,v] : buckets[h(key)]) if (k == key) return v;
        return -1;
    }
    void remove(int key) {
        auto& b = buckets[h(key)];
        b.erase(remove_if(b.begin(), b.end(),
                [&](auto& p){ return p.first == key; }), b.end());
    }
};

int main() {
    vector<string> strs = {"eat","tea","tan","ate","nat","bat"};
    auto groups = groupAnagrams(strs);
    assert(groups.size() == 3);

    assert(longestConsecutive({100,4,200,1,3,2}) == 4);

    MyHashMap hm;
    hm.put(1, 10); hm.put(2, 20);
    assert(hm.get(1) == 10);
    hm.remove(1);
    assert(hm.get(1) == -1);

    cout << "All Module-03 checks passed.\n";
    return 0;
}
