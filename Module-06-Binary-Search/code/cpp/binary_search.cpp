/**
 * Binary Search Patterns
 * Module 06 — Binary Search
 *
 * Compile: g++ -std=c++17 -O2 -o binary_search binary_search.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Classic ──────────────────────────────────────────────────────────────────
int binarySearch(const vector<int>& nums, int target) {
    // Time: O(log n)  Space: O(1)
    int lo = 0, hi = (int)nums.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;
        else if (nums[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}

// ─── Rotated Array ────────────────────────────────────────────────────────────
int searchRotated(const vector<int>& nums, int target) {
    // Time: O(log n)  Space: O(1)
    int lo = 0, hi = (int)nums.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;
        if (nums[lo] <= nums[mid]) {
            if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
            else lo = mid + 1;
        } else {
            if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    return -1;
}

// ─── Min in Rotated ───────────────────────────────────────────────────────────
int findMin(const vector<int>& nums) {
    // Time: O(log n)  Space: O(1)
    int lo = 0, hi = (int)nums.size() - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] > nums[hi]) lo = mid + 1;
        else hi = mid;
    }
    return nums[lo];
}

// ─── Koko Eating Bananas (Answer Space) ──────────────────────────────────────
int minEatingSpeed(const vector<int>& piles, int h) {
    // Time: O(n log m)  Space: O(1)
    auto canFinish = [&](int speed) {
        long long hours = 0;
        for (int p : piles) hours += (p + speed - 1) / speed;
        return hours <= h;
    };
    int lo = 1, hi = *max_element(piles.begin(), piles.end());
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (canFinish(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

int main() {
    assert(binarySearch({-1,0,3,5,9,12}, 9) == 4);
    assert(searchRotated({4,5,6,7,0,1,2}, 0) == 4);
    assert(findMin({3,4,5,1,2}) == 1);
    assert(minEatingSpeed({3,6,7,11}, 8) == 4);
    cout << "All Module-06 checks passed.\n";
    return 0;
}
