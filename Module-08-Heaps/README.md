# Module 08 — Heaps

**Phase:** Interview Depth | **Estimated Days:** 3

## Key Concepts
- Min-Heap and Max-Heap
- Heapify: build heap in O(n)
- Top-K elements pattern
- Two-heap pattern (median of data stream)
- K-way merge
- Priority queue operations

## Time Complexity Table

| Operation | Time |
|-----------|------|
| Insert (heappush) | O(log n) |
| Extract min/max | O(log n) |
| Peek min/max | O(1) |
| Build heap from n items | O(n) |
| Heapify (sift down) | O(log n) |
| Top-K from n items | O(n log k) |

## LeetCode Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 703 | Kth Largest Element in Stream | Easy | Min-Heap |
| 215 | Kth Largest Element in Array | Medium | Min-Heap |
| 347 | Top K Frequent Elements | Medium | Min-Heap |
| 373 | Find K Pairs with Smallest Sums | Medium | Min-Heap |
| 295 | Find Median from Data Stream | Hard | Two-Heap |
| 23 | Merge K Sorted Lists | Hard | K-way merge |
| 621 | Task Scheduler | Medium | Max-Heap |
| 1046 | Last Stone Weight | Easy | Max-Heap |

## Resources
- 📹 NeetCode Heaps: https://www.youtube.com/watch?v=rrbZz23DWHI
- 📹 William Fiset Heaps: https://www.youtube.com/watch?v=HqPJF2L5h9U

## Patterns to Know
```python
import heapq

# Min-Heap (default in Python)
heap = []
heapq.heappush(heap, val)
heapq.heappop(heap)

# Max-Heap: negate values
heapq.heappush(heap, -val)
max_val = -heapq.heappop(heap)

# Top-K largest: maintain min-heap of size k
for num in nums:
    heapq.heappush(heap, num)
    if len(heap) > k:
        heapq.heappop(heap)
# heap[0] = kth largest
```
