"""
Trie (Prefix Tree) Implementations
Module 15 — Tries
"""

from typing import List, Optional


class TrieNode:
    """Single node in a Trie."""
    def __init__(self):
        self.children: dict[str, 'TrieNode'] = {}
        self.is_end: bool = False


class Trie:
    """
    LeetCode 208 — Implement Trie (Prefix Tree).

    Time:  O(L) per insert/search/startsWith  (L = word length)
    Space: O(n × L × alphabet_size)
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Insert word into trie. Time: O(L)"""
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        """Return True if word is in trie. Time: O(L)"""
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        """Return True if any word starts with prefix. Time: O(L)"""
        return self._find(prefix) is not None

    def _find(self, prefix: str) -> Optional[TrieNode]:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node


class WordDictionary:
    """
    LeetCode 211 — Design Add and Search Words Data Structure.
    Supports '.' wildcard in search (matches any character).
    """

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        """Time: O(L)"""
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        """
        Time: O(26^k × L) where k = number of dots
        In practice much faster.
        """
        def dfs(node: TrieNode, i: int) -> bool:
            if i == len(word):
                return node.is_end
            ch = word[i]
            if ch == '.':
                return any(dfs(child, i + 1) for child in node.children.values())
            if ch not in node.children:
                return False
            return dfs(node.children[ch], i + 1)
        return dfs(self.root, 0)


class XORTrie:
    """
    XOR Trie for Maximum XOR problems.
    Stores integers bit by bit (MSB to LSB).

    LeetCode 421 — Maximum XOR of Two Numbers in an Array.
    """
    BITS = 31

    def __init__(self):
        self.root: dict = {}

    def insert(self, num: int) -> None:
        """Time: O(BITS) = O(1)"""
        node = self.root
        for i in range(self.BITS, -1, -1):
            bit = (num >> i) & 1
            if bit not in node:
                node[bit] = {}
            node = node[bit]

    def max_xor(self, num: int) -> int:
        """Find number in trie that maximizes XOR with num. Time: O(BITS)"""
        node = self.root
        xor = 0
        for i in range(self.BITS, -1, -1):
            bit = (num >> i) & 1
            want = 1 - bit  # we want opposite bit to maximize XOR
            if want in node:
                xor |= (1 << i)
                node = node[want]
            else:
                node = node[bit]
        return xor


def find_max_xor(nums: List[int]) -> int:
    """
    LeetCode 421 — Maximum XOR of Two Numbers in an Array.

    Time:  O(n)
    Space: O(n)

    >>> find_max_xor([3,10,5,25,2,8])
    28
    """
    trie = XORTrie()
    for num in nums:
        trie.insert(num)
    return max(trie.max_xor(num) for num in nums)


def search_suggestions(products: List[str], searchWord: str) -> List[List[str]]:
    """
    LeetCode 1268 — Search Suggestions System.
    Return top 3 lexicographic matches for each prefix.

    Time:  O(n log n + m × log n × p)
    Space: O(n × L)

    >>> search_suggestions(["mobile","mouse","moneypot","monitor","mousepad"],"mouse")
    [['mobile', 'moneypot', 'monitor'], ['mobile', 'moneypot', 'monitor'], ['mouse', 'mousepad'], ['mouse', 'mousepad'], ['mouse', 'mousepad']]
    """
    products.sort()
    result = []
    prefix = ""
    for ch in searchWord:
        prefix += ch
        import bisect
        start = bisect.bisect_left(products, prefix)
        matches = []
        for i in range(start, min(start + 3, len(products))):
            if products[i].startswith(prefix):
                matches.append(products[i])
            else:
                break
        result.append(matches)
    return result


if __name__ == "__main__":
    # Trie tests
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") == True
    assert trie.search("app") == False
    assert trie.starts_with("app") == True

    # WordDictionary
    wd = WordDictionary()
    wd.addWord("bad"); wd.addWord("dad"); wd.addWord("mad")
    assert wd.search("pad") == False
    assert wd.search(".ad") == True
    assert wd.search("b..") == True

    # XOR
    assert find_max_xor([3,10,5,25,2,8]) == 28
    print("All trie checks passed.")
