/**
 * Big-O Notation Examples & Analysis
 * Module 01 — Foundations
 *
 * Compile: g++ -std=c++17 -O2 -o big_o big_o_examples.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── O(1) ────────────────────────────────────────────────────────────────────
int getFirst(const vector<int>& arr) {
    // Time: O(1)  Space: O(1)
    return arr.empty() ? -1 : arr[0];
}

// ─── O(log n) ────────────────────────────────────────────────────────────────
int binarySearch(const vector<int>& arr, int target) {
    // Time: O(log n)  Space: O(1)
    int lo = 0, hi = (int)arr.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] == target) return mid;
        else if (arr[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}

// ─── O(n log n) ──────────────────────────────────────────────────────────────
void mergeSort(vector<int>& arr, int lo, int hi) {
    // Time: O(n log n)  Space: O(n)
    if (lo >= hi) return;
    int mid = lo + (hi - lo) / 2;
    mergeSort(arr, lo, mid);
    mergeSort(arr, mid + 1, hi);

    vector<int> tmp;
    int i = lo, j = mid + 1;
    while (i <= mid && j <= hi) {
        if (arr[i] <= arr[j]) tmp.push_back(arr[i++]);
        else tmp.push_back(arr[j++]);
    }
    while (i <= mid) tmp.push_back(arr[i++]);
    while (j <= hi)  tmp.push_back(arr[j++]);
    for (int k = lo; k <= hi; ++k) arr[k] = tmp[k - lo];
}

// ─── O(n²) ───────────────────────────────────────────────────────────────────
void bubbleSort(vector<int>& arr) {
    // Time: O(n²)  Space: O(1)
    int n = arr.size();
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n - i - 1; ++j)
            if (arr[j] > arr[j + 1]) swap(arr[j], arr[j + 1]);
}

// ─── UMPIRE: Two Sum ──────────────────────────────────────────────────────────
vector<int> twoSum(const vector<int>& nums, int target) {
    // Time: O(n)  Space: O(n)
    unordered_map<int,int> seen; // value -> index
    for (int i = 0; i < (int)nums.size(); ++i) {
        int complement = target - nums[i];
        if (seen.count(complement))
            return {seen[complement], i};
        seen[nums[i]] = i;
    }
    return {};
}

// ─── Fibonacci (memoized) ─────────────────────────────────────────────────────
unordered_map<int,long long> memo;
long long fibonacci(int n) {
    // Time: O(n)  Space: O(n)
    if (n <= 1) return n;
    if (memo.count(n)) return memo[n];
    return memo[n] = fibonacci(n-1) + fibonacci(n-2);
}

int main() {
    // Smoke tests
    vector<int> arr = {3,1,4,1,5,9,2,6};
    vector<int> sorted_arr = arr;
    sort(sorted_arr.begin(), sorted_arr.end());
    assert(binarySearch(sorted_arr, 5) != -1);

    auto res = twoSum({2,7,11,15}, 9);
    assert(res[0] == 0 && res[1] == 1);
    assert(fibonacci(10) == 55);

    cout << "All Module-01 checks passed.\n";
    return 0;
}
