/**
 * Arrays & Strings: Two Pointer, Sliding Window, Prefix Sums
 * Module 02 — Arrays & Strings
 *
 * Compile: g++ -std=c++17 -O2 -o arrays arrays_strings.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Two Pointer: Container With Most Water ──────────────────────────────────
int maxArea(vector<int>& height) {
    // Time: O(n)  Space: O(1)
    int lo = 0, hi = (int)height.size() - 1, best = 0;
    while (lo < hi) {
        best = max(best, min(height[lo], height[hi]) * (hi - lo));
        if (height[lo] < height[hi]) lo++;
        else hi--;
    }
    return best;
}

// ─── Two Pointer: 3Sum ────────────────────────────────────────────────────────
vector<vector<int>> threeSum(vector<int> nums) {
    // Time: O(n²)  Space: O(1)
    sort(nums.begin(), nums.end());
    vector<vector<int>> result;
    for (int i = 0; i + 2 < (int)nums.size(); ++i) {
        if (i > 0 && nums[i] == nums[i-1]) continue;
        int lo = i+1, hi = (int)nums.size()-1;
        while (lo < hi) {
            int s = nums[i] + nums[lo] + nums[hi];
            if (s == 0) {
                result.push_back({nums[i], nums[lo], nums[hi]});
                while (lo < hi && nums[lo] == nums[lo+1]) lo++;
                while (lo < hi && nums[hi] == nums[hi-1]) hi--;
                lo++; hi--;
            } else if (s < 0) lo++;
            else hi--;
        }
    }
    return result;
}

// ─── Sliding Window: Longest Substring Without Repeating ────────────────────
int lengthOfLongestSubstring(const string& s) {
    // Time: O(n)  Space: O(1)
    unordered_map<char,int> last;
    int best = 0, left = 0;
    for (int right = 0; right < (int)s.size(); ++right) {
        if (last.count(s[right]) && last[s[right]] >= left)
            left = last[s[right]] + 1;
        last[s[right]] = right;
        best = max(best, right - left + 1);
    }
    return best;
}

// ─── Sliding Window: Min Size Subarray Sum ───────────────────────────────────
int minSubArrayLen(int target, const vector<int>& nums) {
    // Time: O(n)  Space: O(1)
    int left = 0, wsum = 0, best = INT_MAX;
    for (int right = 0; right < (int)nums.size(); ++right) {
        wsum += nums[right];
        while (wsum >= target) {
            best = min(best, right - left + 1);
            wsum -= nums[left++];
        }
    }
    return best == INT_MAX ? 0 : best;
}

// ─── Prefix Sum: Subarray Sum Equals K ──────────────────────────────────────
int subarraySum(const vector<int>& nums, int k) {
    // Time: O(n)  Space: O(n)
    unordered_map<int,int> prefixCount{{0, 1}};
    int count = 0, running = 0;
    for (int v : nums) {
        running += v;
        count += prefixCount[running - k];
        prefixCount[running]++;
    }
    return count;
}

// ─── Kadane's Algorithm ───────────────────────────────────────────────────────
int maxSubArray(const vector<int>& nums) {
    // Time: O(n)  Space: O(1)
    int maxSum = nums[0], curSum = nums[0];
    for (int i = 1; i < (int)nums.size(); ++i) {
        curSum = max(nums[i], curSum + nums[i]);
        maxSum = max(maxSum, curSum);
    }
    return maxSum;
}

// ─── Product Except Self ──────────────────────────────────────────────────────
vector<int> productExceptSelf(const vector<int>& nums) {
    // Time: O(n)  Space: O(1)
    int n = nums.size();
    vector<int> res(n, 1);
    int prefix = 1;
    for (int i = 0; i < n; ++i) { res[i] = prefix; prefix *= nums[i]; }
    int suffix = 1;
    for (int i = n-1; i >= 0; --i) { res[i] *= suffix; suffix *= nums[i]; }
    return res;
}

int main() {
    assert(lengthOfLongestSubstring("abcabcbb") == 3);
    assert(subarraySum({1,1,1}, 2) == 2);
    assert(maxSubArray({-2,1,-3,4,-1,2,1,-5,4}) == 6);
    assert((productExceptSelf({1,2,3,4}) == vector<int>{24,12,8,6}));
    cout << "All Module-02 checks passed.\n";
    return 0;
}
