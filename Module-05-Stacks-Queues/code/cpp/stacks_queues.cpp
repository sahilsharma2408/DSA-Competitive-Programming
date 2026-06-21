/**
 * Stacks & Queues Patterns
 * Module 05 — Stacks & Queues
 *
 * Compile: g++ -std=c++17 -O2 -o stacks_queues stacks_queues.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Valid Parentheses ────────────────────────────────────────────────────────
bool isValid(const string& s) {
    // Time: O(n)  Space: O(n)
    stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') st.push(c);
        else {
            if (st.empty()) return false;
            char top = st.top(); st.pop();
            if ((c==')' && top!='(') || (c==']' && top!='[') || (c=='}' && top!='{'))
                return false;
        }
    }
    return st.empty();
}

// ─── Min Stack ────────────────────────────────────────────────────────────────
class MinStack {
    stack<int> st, minSt;
public:
    void push(int v) {
        st.push(v);
        minSt.push(minSt.empty() ? v : min(v, minSt.top()));
    }
    void pop() { st.pop(); minSt.pop(); }
    int top() { return st.top(); }
    int getMin() { return minSt.top(); }
};

// ─── Daily Temperatures ───────────────────────────────────────────────────────
vector<int> dailyTemperatures(const vector<int>& T) {
    // Monotonic stack: Time O(n)  Space O(n)
    int n = T.size();
    vector<int> res(n, 0);
    stack<int> st;
    for (int i = 0; i < n; ++i) {
        while (!st.empty() && T[st.top()] < T[i]) {
            res[st.top()] = i - st.top();
            st.pop();
        }
        st.push(i);
    }
    return res;
}

// ─── Largest Rectangle in Histogram ──────────────────────────────────────────
int largestRectangleArea(const vector<int>& heights) {
    // Time: O(n)  Space: O(n)
    stack<pair<int,int>> st; // (index, height)
    int maxArea = 0;
    for (int i = 0; i < (int)heights.size(); ++i) {
        int start = i;
        while (!st.empty() && st.top().second > heights[i]) {
            auto [idx, h] = st.top(); st.pop();
            maxArea = max(maxArea, h * (i - idx));
            start = idx;
        }
        st.push({start, heights[i]});
    }
    while (!st.empty()) {
        auto [idx, h] = st.top(); st.pop();
        maxArea = max(maxArea, h * ((int)heights.size() - idx));
    }
    return maxArea;
}

// ─── Sliding Window Maximum ───────────────────────────────────────────────────
vector<int> maxSlidingWindow(const vector<int>& nums, int k) {
    // Deque: Time O(n)  Space O(k)
    deque<int> dq;
    vector<int> res;
    for (int i = 0; i < (int)nums.size(); ++i) {
        while (!dq.empty() && dq.front() < i - k + 1) dq.pop_front();
        while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();
        dq.push_back(i);
        if (i >= k - 1) res.push_back(nums[dq.front()]);
    }
    return res;
}

int main() {
    assert(isValid("()[]{}") == true);
    assert(isValid("([)]") == false);
    assert(largestRectangleArea({2,1,5,6,2,3}) == 10);
    assert((maxSlidingWindow({1,3,-1,-3,5,3,6,7}, 3) == vector<int>{3,3,5,5,6,7}));
    cout << "All Module-05 checks passed.\n";
    return 0;
}
