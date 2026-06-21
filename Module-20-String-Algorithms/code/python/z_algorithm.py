"""
Z-Algorithm for Pattern Matching
Module 20 — String Algorithms
"""

from typing import List


def z_function(s: str) -> List[int]:
    """
    Compute Z-array.
    z[i] = length of longest string starting from s[i] that matches a prefix of s.
    z[0] = 0 by convention.

    Time:  O(n)
    Space: O(n)

    >>> z_function("aabxaa")
    [0, 1, 0, 0, 2, 1]
    >>> z_function("aaaaa")
    [0, 4, 3, 2, 1]
    """
    n = len(s)
    z = [0] * n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def z_search(text: str, pattern: str) -> List[int]:
    """
    Find all occurrences of pattern in text using Z-algorithm.
    Concatenate: pattern + '$' + text, run Z-function.
    Positions where z[i] >= len(pattern) are matches.

    Time:  O(n + m)
    Space: O(n + m)

    >>> z_search("AABAACAADAABAABA", "AABA")
    [0, 9, 12]
    """
    m = len(pattern)
    combined = pattern + '$' + text
    z = z_function(combined)
    return [i - m - 1 for i in range(m + 1, len(combined)) if z[i] >= m]


def string_period(s: str) -> int:
    """
    Find minimum period of string using Z-algorithm.
    Period p: s[i] == s[i % p] for all i.

    Time:  O(n)
    Space: O(n)

    >>> string_period("abcabcabc")
    3
    >>> string_period("aaaaaa")
    1
    """
    n = len(s)
    z = z_function(s)
    for p in range(1, n):
        if z[p] >= n - p:
            return p
    return n


def manacher(s: str) -> List[int]:
    """
    Manacher's Algorithm.
    Returns p[i] = radius of longest palindrome centered at i
    (in the transformed string '#a#b#c#...' form).

    Time:  O(n)
    Space: O(n)

    >>> max(manacher("babad"))
    2
    """
    # Transform: insert '#' between chars and at boundaries
    t = '#' + '#'.join(s) + '#'
    n = len(t)
    p = [0] * n
    c = r = 0  # center, right boundary
    for i in range(n):
        mirror = 2 * c - i
        if i < r:
            p[i] = min(r - i, p[mirror])
        while i + p[i] + 1 < n and i - p[i] - 1 >= 0 and t[i+p[i]+1] == t[i-p[i]-1]:
            p[i] += 1
        if i + p[i] > r:
            c, r = i, i + p[i]
    return p


def longest_palindromic_substring_manacher(s: str) -> str:
    """
    Find longest palindromic substring using Manacher's O(n) algorithm.

    Time:  O(n)
    Space: O(n)

    >>> longest_palindromic_substring_manacher("babad")
    'bab'
    """
    p = manacher(s)
    max_len, center = max((v, i) for i, v in enumerate(p))
    start = (center - max_len) // 2
    return s[start: start + max_len]


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert z_search("AABAACAADAABAABA", "AABA") == [0, 9, 12]
    assert string_period("abcabcabc") == 3
    assert longest_palindromic_substring_manacher("racecar") == "racecar"
    print("All z_algorithm/manacher checks passed.")
