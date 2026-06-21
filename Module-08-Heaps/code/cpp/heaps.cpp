/**
 * Heap Patterns
 * Module 08 — Heaps
 *
 * Compile: g++ -std=c++17 -O2 -o heaps heaps.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Kth Largest ──────────────────────────────────────────────────────────────
int findKthLargest(vector<int>& nums, int k) {
    // Min-heap of size k: Time O(n log k)  Space O(k)
    priority_queue<int, vector<int>, greater<int>> pq;
    for (int n : nums) {
        pq.push(n);
        if ((int)pq.size() > k) pq.pop();
    }
    return pq.top();
}

// ─── Top K Frequent ───────────────────────────────────────────────────────────
vector<int> topKFrequent(const vector<int>& nums, int k) {
    // Time: O(n log k)
    unordered_map<int,int> freq;
    for (int n : nums) freq[n]++;
    // min-heap of (freq, val)
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<>> pq;
    for (auto& [v, f] : freq) {
        pq.push({f, v});
        if ((int)pq.size() > k) pq.pop();
    }
    vector<int> res;
    while (!pq.empty()) { res.push_back(pq.top().second); pq.pop(); }
    return res;
}

// ─── Median Finder ────────────────────────────────────────────────────────────
class MedianFinder {
    priority_queue<int> lo;                            // max-heap
    priority_queue<int, vector<int>, greater<int>> hi; // min-heap
public:
    void addNum(int num) {
        lo.push(num);
        if (!hi.empty() && lo.top() > hi.top()) {
            hi.push(lo.top()); lo.pop();
        }
        if (lo.size() > hi.size() + 1) { hi.push(lo.top()); lo.pop(); }
        else if (hi.size() > lo.size()) { lo.push(hi.top()); hi.pop(); }
    }
    double findMedian() {
        if (lo.size() > hi.size()) return lo.top();
        return (lo.top() + hi.top()) / 2.0;
    }
};

// ─── Last Stone Weight ────────────────────────────────────────────────────────
int lastStoneWeight(vector<int> stones) {
    priority_queue<int> pq(stones.begin(), stones.end());
    while (pq.size() > 1) {
        int y = pq.top(); pq.pop();
        int x = pq.top(); pq.pop();
        if (x != y) pq.push(y - x);
    }
    return pq.empty() ? 0 : pq.top();
}

int main() {
    vector<int> nums = {3,2,1,5,6,4};
    assert(findKthLargest(nums, 2) == 5);

    MedianFinder mf;
    mf.addNum(1); mf.addNum(2);
    assert(mf.findMedian() == 1.5);
    mf.addNum(3);
    assert(mf.findMedian() == 2.0);

    assert(lastStoneWeight({2,7,4,1,8,1}) == 1);
    cout << "All Module-08 checks passed.\n";
    return 0;
}
