# Module 15 — Tries (Prefix Trees)

**Phase:** Interview Depth | **Estimated Days:** 3

## Key Concepts
- Trie (prefix tree) structure
- Insert, Search, StartsWith operations
- Word Dictionary with wildcards
- Maximum XOR pair (XOR Trie)
- Autocomplete systems

## Time Complexity Table

| Operation | Time | Space |
|-----------|------|-------|
| Insert word of length L | O(L) | O(L × alphabet) |
| Search word | O(L) | O(1) |
| StartsWith | O(L) | O(1) |
| Build trie for n words | O(n × avg_L) | O(n × avg_L × alphabet) |

## LeetCode Problems
| # | Problem | Difficulty |
|---|---------|------------|
| 208 | Implement Trie | Medium |
| 211 | Design Add and Search Words | Medium |
| 212 | Word Search II | Hard |
| 421 | Maximum XOR of Two Numbers | Medium |
| 1268 | Search Suggestions System | Medium |

## Resources
- 📹 NeetCode Trie: https://www.youtube.com/watch?v=8PgAmwSCtqw
- 📹 NeetCode Word Search II: https://www.youtube.com/watch?v=asbcE9mZz_U

## Patterns to Know
```python
class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.is_end: bool = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
```
