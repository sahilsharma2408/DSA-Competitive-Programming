/**
 * Binary Tree Implementations and Patterns
 * Module 07 — Trees
 *
 * Compile: g++ -std=c++17 -O2 -o binary_tree binary_tree.cpp
 */

#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v=0, TreeNode* l=nullptr, TreeNode* r=nullptr)
        : val(v), left(l), right(r) {}
};

// ─── Traversals ───────────────────────────────────────────────────────────────
vector<int> inorder(TreeNode* root) {
    vector<int> res;
    stack<TreeNode*> st;
    TreeNode* cur = root;
    while (cur || !st.empty()) {
        while (cur) { st.push(cur); cur = cur->left; }
        cur = st.top(); st.pop();
        res.push_back(cur->val);
        cur = cur->right;
    }
    return res;
}

// ─── Max Depth ────────────────────────────────────────────────────────────────
int maxDepth(TreeNode* root) {
    if (!root) return 0;
    return 1 + max(maxDepth(root->left), maxDepth(root->right));
}

// ─── Level Order ──────────────────────────────────────────────────────────────
vector<vector<int>> levelOrder(TreeNode* root) {
    if (!root) return {};
    vector<vector<int>> res;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        int sz = q.size();
        vector<int> level;
        for (int i = 0; i < sz; ++i) {
            auto node = q.front(); q.pop();
            level.push_back(node->val);
            if (node->left)  q.push(node->left);
            if (node->right) q.push(node->right);
        }
        res.push_back(level);
    }
    return res;
}

// ─── Diameter ─────────────────────────────────────────────────────────────────
int diameter = 0;
int depth(TreeNode* node) {
    if (!node) return 0;
    int l = depth(node->left), r = depth(node->right);
    diameter = max(diameter, l + r);
    return 1 + max(l, r);
}
int diameterOfBinaryTree(TreeNode* root) {
    diameter = 0; depth(root); return diameter;
}

// ─── LCA ──────────────────────────────────────────────────────────────────────
TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    if (!root || root == p || root == q) return root;
    auto left  = lowestCommonAncestor(root->left,  p, q);
    auto right = lowestCommonAncestor(root->right, p, q);
    if (left && right) return root;
    return left ? left : right;
}

// ─── Max Path Sum ─────────────────────────────────────────────────────────────
int maxPathSum_val;
int dfsPath(TreeNode* node) {
    if (!node) return 0;
    int l = max(dfsPath(node->left),  0);
    int r = max(dfsPath(node->right), 0);
    maxPathSum_val = max(maxPathSum_val, node->val + l + r);
    return node->val + max(l, r);
}
int maxPathSum(TreeNode* root) {
    maxPathSum_val = INT_MIN;
    dfsPath(root);
    return maxPathSum_val;
}

// ─── Serialize / Deserialize ──────────────────────────────────────────────────
string serialize(TreeNode* root) {
    if (!root) return "N";
    string res;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        auto node = q.front(); q.pop();
        if (node) {
            res += to_string(node->val) + ",";
            q.push(node->left);
            q.push(node->right);
        } else res += "N,";
    }
    return res;
}

TreeNode* deserialize(const string& data) {
    if (data == "N") return nullptr;
    stringstream ss(data);
    string token;
    vector<string> tokens;
    while (getline(ss, token, ',')) tokens.push_back(token);
    if (tokens.empty() || tokens[0] == "N") return nullptr;
    TreeNode* root = new TreeNode(stoi(tokens[0]));
    queue<TreeNode*> q;
    q.push(root);
    int i = 1;
    while (!q.empty() && i < (int)tokens.size()) {
        auto node = q.front(); q.pop();
        if (tokens[i] != "N") { node->left = new TreeNode(stoi(tokens[i])); q.push(node->left); }
        i++;
        if (i < (int)tokens.size() && tokens[i] != "N") { node->right = new TreeNode(stoi(tokens[i])); q.push(node->right); }
        i++;
    }
    return root;
}

int main() {
    // Build: [1,2,3,4,5]
    TreeNode* root = new TreeNode(1,
        new TreeNode(2, new TreeNode(4), new TreeNode(5)),
        new TreeNode(3));

    assert((inorder(root) == vector<int>{4,2,5,1,3}));
    assert(maxDepth(root) == 3);
    assert(diameterOfBinaryTree(root) == 3);

    string s = serialize(root);
    TreeNode* r2 = deserialize(s);
    assert(inorder(r2) == inorder(root));

    cout << "All Module-07 checks passed.\n";
    return 0;
}
