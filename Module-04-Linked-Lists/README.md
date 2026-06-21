# Module 04 — Linked Lists

**Phase:** Fundamentals | **Estimated Days:** 4

## Key Concepts
- Singly Linked List (node structure, traversal, insertion, deletion)
- Doubly Linked List
- Fast & Slow Pointer (Floyd's Cycle Detection)
- In-place Reversal (iterative & recursive)
- Merge two sorted lists
- LRU Cache (DLL + HashMap)

## Time Complexity Table

| Operation | Singly LL | Doubly LL |
|-----------|-----------|-----------|
| Access by index | O(n) | O(n) |
| Insert at head | O(1) | O(1) |
| Insert at tail (with tail ptr) | O(1) | O(1) |
| Delete by value | O(n) | O(n) |
| Delete by node (given ptr) | O(n) | O(1) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 206 | Reverse Linked List | Easy | Reversal |
| 21 | Merge Two Sorted Lists | Easy | Merge |
| 141 | Linked List Cycle | Easy | Fast/Slow |
| 142 | Linked List Cycle II | Medium | Fast/Slow |
| 19 | Remove Nth Node From End | Medium | Fast/Slow |
| 143 | Reorder List | Medium | Fast/Slow + Reverse |
| 23 | Merge K Sorted Lists | Hard | Heap/Divide |
| 146 | LRU Cache | Medium | DLL + HashMap |

## Resources
- 📹 NeetCode Linked Lists: https://www.youtube.com/watch?v=8ADYQTc_ysE

## Patterns to Know
```python
# Dummy head node simplifies edge cases
dummy = ListNode(0)
dummy.next = head
curr = dummy
# ...
return dummy.next

# Fast/Slow pointer
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
# slow is at midpoint
```
