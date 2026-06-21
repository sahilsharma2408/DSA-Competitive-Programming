"""
Linked List Implementations and Patterns
Module 04 — Linked Lists

Covers: SinglyLL, DoublyLL, Fast/Slow pointer, Reversal, LRU Cache
"""

from typing import Optional
from collections import OrderedDict


class ListNode:
    """Singly linked list node."""
    def __init__(self, val: int = 0, next: 'Optional[ListNode]' = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        vals = []
        cur = self
        while cur:
            vals.append(str(cur.val))
            cur = cur.next
        return " -> ".join(vals)


def list_from_array(arr: list) -> Optional[ListNode]:
    """Helper: build linked list from Python list."""
    dummy = ListNode()
    cur = dummy
    for v in arr:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def array_from_list(head: Optional[ListNode]) -> list:
    """Helper: convert linked list to Python list."""
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ─── Reversal ────────────────────────────────────────────────────────────────

def reverse_list_iterative(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    LeetCode 206 — Reverse Linked List (iterative).

    Time:  O(n)
    Space: O(1)

    >>> array_from_list(reverse_list_iterative(list_from_array([1,2,3,4,5])))
    [5, 4, 3, 2, 1]
    """
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    LeetCode 206 — Reverse Linked List (recursive).

    Time:  O(n)
    Space: O(n)  call stack
    """
    if not head or not head.next:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head


# ─── Merge ───────────────────────────────────────────────────────────────────

def merge_two_sorted_lists(
    l1: Optional[ListNode], l2: Optional[ListNode]
) -> Optional[ListNode]:
    """
    LeetCode 21 — Merge Two Sorted Lists.

    Time:  O(m + n)
    Space: O(1)

    >>> array_from_list(merge_two_sorted_lists(list_from_array([1,2,4]), list_from_array([1,3,4])))
    [1, 1, 2, 3, 4, 4]
    """
    dummy = ListNode()
    cur = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            cur.next = l1; l1 = l1.next
        else:
            cur.next = l2; l2 = l2.next
        cur = cur.next
    cur.next = l1 or l2
    return dummy.next


# ─── Fast / Slow Pointer ─────────────────────────────────────────────────────

def has_cycle(head: Optional[ListNode]) -> bool:
    """
    LeetCode 141 — Linked List Cycle.
    Floyd's Cycle Detection Algorithm.

    Time:  O(n)
    Space: O(1)
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def detect_cycle(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    LeetCode 142 — Linked List Cycle II.
    Find the node where cycle begins.

    Math insight: after meeting, move one pointer to head.
    Both move at speed 1; they meet at cycle start.

    Time:  O(n)
    Space: O(1)
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            # Find cycle start
            start = head
            while start is not slow:
                start = start.next
                slow = slow.next
            return start
    return None


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """
    LeetCode 19 — Remove Nth Node From End of List.
    One pass using two pointers n apart.

    Time:  O(L)
    Space: O(1)

    >>> array_from_list(remove_nth_from_end(list_from_array([1,2,3,4,5]), 2))
    [1, 2, 3, 5]
    """
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n + 1):
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next


def find_middle(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Find middle node (for even length, returns second middle).

    Time:  O(n)
    Space: O(1)
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def reorder_list(head: Optional[ListNode]) -> None:
    """
    LeetCode 143 — Reorder List.
    L0 → Ln → L1 → Ln-1 → L2 → ...

    Steps:
    1. Find middle
    2. Reverse second half
    3. Merge two halves

    Time:  O(n)
    Space: O(1)
    """
    if not head or not head.next:
        return

    # Step 1: find middle
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # Step 2: reverse second half
    second = slow.next
    slow.next = None
    second = reverse_list_iterative(second)

    # Step 3: merge
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first = tmp1
        second = tmp2


# ─── LRU Cache ───────────────────────────────────────────────────────────────

class DLinkedNode:
    """Doubly linked list node for LRU cache."""
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev: Optional['DLinkedNode'] = None
        self.next: Optional['DLinkedNode'] = None


class LRUCache:
    """
    LeetCode 146 — LRU Cache.
    O(1) get and put using DLL + HashMap.

    The DLL keeps order: head.next = most recent, tail.prev = least recent.
    """

    def __init__(self, capacity: int):
        """
        Time:  O(1)
        Space: O(capacity)
        """
        self.capacity = capacity
        self.cache: dict[int, DLinkedNode] = {}
        # Sentinel nodes to avoid null checks
        self.head = DLinkedNode()
        self.tail = DLinkedNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: DLinkedNode) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _insert_front(self, node: DLinkedNode) -> None:
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        """Time: O(1)"""
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._insert_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        """Time: O(1)"""
        if key in self.cache:
            self._remove(self.cache[key])
        node = DLinkedNode(key, value)
        self.cache[key] = node
        self._insert_front(node)
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]


if __name__ == "__main__":
    import doctest
    doctest.testmod()

    # LRU Cache test
    lru = LRUCache(2)
    lru.put(1, 1); lru.put(2, 2)
    assert lru.get(1) == 1
    lru.put(3, 3)         # evicts key 2
    assert lru.get(2) == -1
    lru.put(4, 4)         # evicts key 1
    assert lru.get(1) == -1
    assert lru.get(3) == 3
    assert lru.get(4) == 4
    print("All linked_list checks passed.")
