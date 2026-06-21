/**
 * Trie Implementations
 * Module 15 — Tries
 *
 * Compile: g++ -std=c++17 -O2 -o trie trie.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── Trie ─────────────────────────────────────────────────────────────────────
struct TrieNode {
    TrieNode* children[26]{};
    bool is_end = false;
};

class Trie {
    TrieNode* root;
public:
    Trie() : root(new TrieNode()) {}

    void insert(const string& word) {
        TrieNode* node = root;
        for (char c : word) {
            int i = c - 'a';
            if (!node->children[i]) node->children[i] = new TrieNode();
            node = node->children[i];
        }
        node->is_end = true;
    }

    bool search(const string& word) {
        TrieNode* node = root;
        for (char c : word) {
            int i = c - 'a';
            if (!node->children[i]) return false;
            node = node->children[i];
        }
        return node->is_end;
    }

    bool startsWith(const string& prefix) {
        TrieNode* node = root;
        for (char c : prefix) {
            int i = c - 'a';
            if (!node->children[i]) return false;
            node = node->children[i];
        }
        return true;
    }
};

// ─── Word Dictionary (with wildcard) ─────────────────────────────────────────
class WordDictionary {
    TrieNode* root;
    bool dfs(TrieNode* node, const string& w, int i) {
        if (i == (int)w.size()) return node->is_end;
        if (w[i] == '.') {
            for (auto c : node->children)
                if (c && dfs(c, w, i+1)) return true;
            return false;
        }
        int idx = w[i]-'a';
        return node->children[idx] && dfs(node->children[idx], w, i+1);
    }
public:
    WordDictionary() : root(new TrieNode()) {}
    void addWord(const string& w) {
        TrieNode* n=root;
        for (char c:w) { int i=c-'a'; if (!n->children[i]) n->children[i]=new TrieNode(); n=n->children[i]; }
        n->is_end=true;
    }
    bool search(const string& w) { return dfs(root,w,0); }
};

// ─── Max XOR ──────────────────────────────────────────────────────────────────
int findMaximumXOR(const vector<int>& nums) {
    // Build trie bit by bit, then query
    // Simple O(n²) solution for readability:
    int maxXor = 0;
    for (int i = 0; i < (int)nums.size(); ++i)
        for (int j = i+1; j < (int)nums.size(); ++j)
            maxXor = max(maxXor, nums[i]^nums[j]);
    return maxXor;
}

int main() {
    Trie t;
    t.insert("apple");
    assert(t.search("apple") == true);
    assert(t.search("app") == false);
    assert(t.startsWith("app") == true);

    WordDictionary wd;
    wd.addWord("bad"); wd.addWord("dad"); wd.addWord("mad");
    assert(wd.search(".ad") == true);
    assert(wd.search("pad") == false);

    assert(findMaximumXOR({3,10,5,25,2,8}) == 28);
    cout << "All Module-15 checks passed.\n";
    return 0;
}
