/**
 * Backtracking Patterns
 * Module 10 — Backtracking
 *
 * Compile: g++ -std=c++17 -O2 -o backtracking backtracking.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Subsets ──────────────────────────────────────────────────────────────────
vector<vector<int>> subsets(vector<int>& nums) {
    vector<vector<int>> res;
    vector<int> path;
    function<void(int)> bt = [&](int start) {
        res.push_back(path);
        for (int i = start; i < (int)nums.size(); ++i) {
            path.push_back(nums[i]);
            bt(i + 1);
            path.pop_back();
        }
    };
    bt(0);
    return res;
}

// ─── Permutations ────────────────────────────────────────────────────────────
vector<vector<int>> permute(vector<int> nums) {
    vector<vector<int>> res;
    sort(nums.begin(), nums.end());
    do { res.push_back(nums); } while (next_permutation(nums.begin(), nums.end()));
    return res;
}

// ─── Combination Sum ──────────────────────────────────────────────────────────
vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
    sort(candidates.begin(), candidates.end());
    vector<vector<int>> res;
    vector<int> path;
    function<void(int,int)> bt = [&](int start, int rem) {
        if (rem == 0) { res.push_back(path); return; }
        for (int i = start; i < (int)candidates.size(); ++i) {
            if (candidates[i] > rem) break;
            path.push_back(candidates[i]);
            bt(i, rem - candidates[i]);
            path.pop_back();
        }
    };
    bt(0, target);
    return res;
}

// ─── N-Queens ─────────────────────────────────────────────────────────────────
vector<vector<string>> solveNQueens(int n) {
    vector<vector<string>> res;
    vector<string> board(n, string(n, '.'));
    set<int> cols, pos_diag, neg_diag;
    function<void(int)> bt = [&](int row) {
        if (row == n) { res.push_back(board); return; }
        for (int col = 0; col < n; ++col) {
            if (cols.count(col) || pos_diag.count(row+col) || neg_diag.count(row-col)) continue;
            cols.insert(col); pos_diag.insert(row+col); neg_diag.insert(row-col);
            board[row][col] = 'Q';
            bt(row + 1);
            board[row][col] = '.';
            cols.erase(col); pos_diag.erase(row+col); neg_diag.erase(row-col);
        }
    };
    bt(0);
    return res;
}

int main() {
    vector<int> nums = {1,2,3};
    assert(subsets(nums).size() == 8);
    assert(permute(nums).size() == 6);

    vector<int> cands = {2,3,6,7};
    assert(combinationSum(cands, 7).size() == 2);
    assert(solveNQueens(4).size() == 2);
    cout << "All Module-10 checks passed.\n";
    return 0;
}
