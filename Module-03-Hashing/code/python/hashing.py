"""
Hashing Patterns
Module 03 — Hashing

Covers: HashMap, HashSet, frequency counting, grouping
"""

from typing import List
from collections import defaultdict, Counter


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """
    LeetCode 49 — Group Anagrams.
    Group strings that are anagrams of each other.

    Key: sorted(word) is the canonical form of each anagram group.

    Time:  O(n * k log k)  where k = max word length
    Space: O(n * k)

    >>> sorted(group_anagrams(["eat","tea","tan","ate","nat","bat"]), key=sorted)
    [['bat'], ['eat', 'tea', 'ate'], ['tan', 'nat']]
    """
    groups: dict[str, List[str]] = defaultdict(list)
    for word in strs:
        key = "".join(sorted(word))
        groups[key].append(word)
    return list(groups.values())


def longest_consecutive_sequence(nums: List[int]) -> int:
    """
    LeetCode 128 — Longest Consecutive Sequence.
    Must run in O(n).

    Insight: only start counting from the beginning of a sequence
             (i.e., when num-1 is NOT in the set).

    Time:  O(n)
    Space: O(n)

    >>> longest_consecutive_sequence([100, 4, 200, 1, 3, 2])
    4
    """
    num_set = set(nums)
    best = 0
    for num in num_set:
        if num - 1 not in num_set:  # start of sequence
            length = 1
            while num + length in num_set:
                length += 1
            best = max(best, length)
    return best


def is_valid_sudoku(board: List[List[str]]) -> bool:
    """
    LeetCode 36 — Valid Sudoku.
    Validate rows, columns, and 3x3 boxes simultaneously.

    Time:  O(1)  (9x9 fixed)
    Space: O(1)

    """
    rows = defaultdict(set)
    cols = defaultdict(set)
    boxes = defaultdict(set)

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue
            box_key = (r // 3, c // 3)
            if val in rows[r] or val in cols[c] or val in boxes[box_key]:
                return False
            rows[r].add(val)
            cols[c].add(val)
            boxes[box_key].add(val)
    return True


class HashMapFromScratch:
    """
    Hash Map implementation using separate chaining.
    For educational purposes.

    Time:  O(1) amortized for get/put/remove
    Space: O(n)
    """

    def __init__(self, capacity: int = 1000):
        self.capacity = capacity
        self.buckets: List[List] = [[] for _ in range(capacity)]

    def _hash(self, key: int) -> int:
        return key % self.capacity

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[self._hash(key)]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key: int) -> int:
        bucket = self.buckets[self._hash(key)]
        for k, v in bucket:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        bucket = self.buckets[self._hash(key)]
        self.buckets[self._hash(key)] = [(k, v) for k, v in bucket if k != key]


def word_pattern(pattern: str, s: str) -> bool:
    """
    LeetCode 290 — Word Pattern.
    Bijection check between chars and words.

    Time:  O(n)
    Space: O(n)

    >>> word_pattern("abba", "dog cat cat dog")
    True
    >>> word_pattern("abba", "dog cat cat fish")
    False
    """
    words = s.split()
    if len(pattern) != len(words):
        return False
    char_to_word: dict[str, str] = {}
    word_to_char: dict[str, str] = {}
    for ch, word in zip(pattern, words):
        if ch in char_to_word and char_to_word[ch] != word:
            return False
        if word in word_to_char and word_to_char[word] != ch:
            return False
        char_to_word[ch] = word
        word_to_char[word] = ch
    return True


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert longest_consecutive_sequence([100,4,200,1,3,2]) == 4
    assert word_pattern("abba", "dog cat cat dog") == True
    hm = HashMapFromScratch()
    hm.put(1, 10); hm.put(2, 20)
    assert hm.get(1) == 10
    hm.remove(1)
    assert hm.get(1) == -1
    print("All hashing checks passed.")
