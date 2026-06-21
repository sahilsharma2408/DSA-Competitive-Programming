"""
KMP Pattern Matching Algorithm
Module 20 — String Algorithms
"""

from typing import List


def build_failure_function(pattern: str) -> List[int]:
    """
    Build KMP failure function (partial match table).
    lps[i] = length of longest proper prefix of pattern[:i+1]
             that is also a suffix.

    Time:  O(m)  where m = len(pattern)
    Space: O(m)

    >>> build_failure_function("aabaabaaa")
    [0, 1, 0, 1, 2, 3, 4, 5, 2]
    """
    m = len(pattern)
    lps = [0] * m
    length = 0  # length of previous longest prefix suffix
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]  # don't increment i
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    """
    KMP pattern matching. Returns list of all starting indices.

    Time:  O(n + m)
    Space: O(m)

    >>> kmp_search("AABAACAADAABAABA", "AABA")
    [0, 9, 12]
    """
    if not pattern:
        return []
    n, m = len(text), len(pattern)
    lps = build_failure_function(pattern)
    matches = []
    i = j = 0  # i = text index, j = pattern index
    while i < n:
        if text[i] == pattern[j]:
            i += 1; j += 1
        if j == m:
            matches.append(i - j)
            j = lps[j - 1]
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return matches


def repeated_substring_pattern(s: str) -> bool:
    """
    LeetCode 459 — Repeated Substring Pattern.
    Use KMP: if lps[-1] > 0 and len(s) % (len(s) - lps[-1]) == 0.

    Time:  O(n)
    Space: O(n)

    >>> repeated_substring_pattern("abcabcabcabc")
    True
    >>> repeated_substring_pattern("aba")
    False
    """
    lps = build_failure_function(s)
    n = len(s)
    suffix = lps[-1]
    return suffix > 0 and n % (n - suffix) == 0


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert kmp_search("AABAACAADAABAABA", "AABA") == [0, 9, 12]
    assert repeated_substring_pattern("abcabcabcabc") == True
    print("All KMP checks passed.")
