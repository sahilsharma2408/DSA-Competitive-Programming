/**
 * Linked List Implementations and Patterns
 * Module 04 — Linked Lists
 *
 * Compile: g++ -std=c++17 -O2 -o linked_list linked_list.cpp
 */

#include <bits/stdc++.h>
using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v = 0, ListNode* n = nullptr) : val(v), next(n) {}
};

ListNode* fromVec(const vector<int>& v) {
    ListNode dummy; ListNode* cur = &dummy;
    for (int x : v) { cur->next = new ListNode(x); cur = cur->next; }
    return dummy.next;
}
vector<int> toVec(ListNode* h) {
    vector<int> r;
    while (h) { r.push_back(h->val); h = h->next; }
    return r;
}

// ─── Reverse ─────────────────────────────────────────────────────────────────
ListNode* reverseList(ListNode* head) {
    // Time: O(n)  Space: O(1)
    ListNode* prev = nullptr;
    while (head) {
        ListNode* nxt = head->next;
        head->next = prev;
        prev = head;
        head = nxt;
    }
    return prev;
}

// ─── Merge Two Sorted ────────────────────────────────────────────────────────
ListNode* mergeTwoLists(ListNode* l1, ListNode* l2) {
    // Time: O(m+n)  Space: O(1)
    ListNode dummy;
    ListNode* cur = &dummy;
    while (l1 && l2) {
        if (l1->val <= l2->val) { cur->next = l1; l1 = l1->next; }
        else { cur->next = l2; l2 = l2->next; }
        cur = cur->next;
    }
    cur->next = l1 ? l1 : l2;
    return dummy.next;
}

// ─── Cycle Detection ─────────────────────────────────────────────────────────
bool hasCycle(ListNode* head) {
    // Floyd's algorithm: Time O(n)  Space O(1)
    ListNode* slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}

// ─── Remove Nth From End ──────────────────────────────────────────────────────
ListNode* removeNthFromEnd(ListNode* head, int n) {
    // Time: O(L)  Space: O(1)
    ListNode dummy(0, head);
    ListNode* fast = &dummy, *slow = &dummy;
    for (int i = 0; i <= n; ++i) fast = fast->next;
    while (fast) { slow = slow->next; fast = fast->next; }
    ListNode* del = slow->next;
    slow->next = slow->next->next;
    delete del;
    return dummy.next;
}

// ─── LRU Cache ───────────────────────────────────────────────────────────────
class LRUCache {
    struct Node { int key, val; Node *prev, *next; };
    int cap;
    unordered_map<int, Node*> cache;
    Node *head, *tail;

    void remove(Node* n) { n->prev->next = n->next; n->next->prev = n->prev; }
    void insertFront(Node* n) {
        n->next = head->next; n->prev = head;
        head->next->prev = n; head->next = n;
    }
public:
    LRUCache(int capacity) : cap(capacity) {
        head = new Node{0,0,nullptr,nullptr};
        tail = new Node{0,0,nullptr,nullptr};
        head->next = tail; tail->prev = head;
    }
    int get(int key) {
        if (!cache.count(key)) return -1;
        remove(cache[key]); insertFront(cache[key]);
        return cache[key]->val;
    }
    void put(int key, int value) {
        if (cache.count(key)) remove(cache[key]);
        else if ((int)cache.size() == cap) {
            Node* lru = tail->prev;
            remove(lru); cache.erase(lru->key); delete lru;
        }
        Node* n = new Node{key, value};
        cache[key] = n; insertFront(n);
    }
};

int main() {
    auto r = reverseList(fromVec({1,2,3,4,5}));
    assert((toVec(r) == vector<int>{5,4,3,2,1}));

    auto m = mergeTwoLists(fromVec({1,2,4}), fromVec({1,3,4}));
    assert((toVec(m) == vector<int>{1,1,2,3,4,4}));

    LRUCache lru(2);
    lru.put(1,1); lru.put(2,2);
    assert(lru.get(1) == 1);
    lru.put(3,3);
    assert(lru.get(2) == -1);

    cout << "All Module-04 checks passed.\n";
    return 0;
}
