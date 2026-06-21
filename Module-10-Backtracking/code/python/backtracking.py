"""
Backtracking Patterns
Module 10 — Backtracking

Framework: Choose -> Explore -> Un-choose
"""

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    """
    LeetCode 78 — Subsets.
    Generate all 2^n subsets.

    Time:  O(n x 2^n)
    Space: O(n)  recursion depth

    >>> sorted(map(tuple, subsets([1,2,3])))
    [(), (1,), (1, 2), (1, 2, 3), (1, 3), (2,), (2, 3), (3,)]
    """
    result = []
    def bt(start: int, path: List[int]) -> None:
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            bt(i + 1, path)
            path.pop()
    bt(0, [])
    return result


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """
    LeetCode 90 — Subsets II (array may contain duplicates).
    Sort first, then skip duplicate elements at the same level.

    Time:  O(n x 2^n)
    Space: O(n)

    >>> sorted(map(tuple, subsets_with_dup([1,2,2])))
    [(), (1,), (1, 2), (1, 2, 2), (2,), (2, 2)]
    """
    nums.sort()
    result = []
    def bt(start: int, path: List[int]) -> None:
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue  # skip duplicate
            path.append(nums[i])
            bt(i + 1, path)
            path.pop()
    bt(0, [])
    return result


def permutations(nums: List[int]) -> List[List[int]]:
    """
    LeetCode 46 — Permutations.

    Time:  O(n x n!)
    Space: O(n)

    >>> sorted(map(tuple, permutations([1,2,3])))
    [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]
    """
    result = []
    def bt(path: List[int], remaining: List[int]) -> None:
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            path.append(remaining[i])
            bt(path, remaining[:i] + remaining[i+1:])
            path.pop()
    bt([], nums)
    return result


def permutations_ii(nums: List[int]) -> List[List[int]]:
    """
    LeetCode 47 — Permutations II (may contain duplicates).

    Time:  O(n x n!)
    Space: O(n)
    """
    nums.sort()
    result = []
    used = [False] * len(nums)

    def bt(path: List[int]) -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                continue  # skip duplicates
            used[i] = True
            path.append(nums[i])
            bt(path)
            path.pop()
            used[i] = False
    bt([])
    return result


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """
    LeetCode 39 — Combination Sum.
    Candidates can be reused; find all unique combos summing to target.

    Time:  O(n^(t/m))  t=target, m=min(candidates)
    Space: O(t/m)

    >>> sorted(map(tuple, combination_sum([2,3,6,7], 7)))
    [(2, 2, 3), (7,)]
    """
    candidates.sort()
    result = []
    def bt(start: int, path: List[int], remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            bt(i, path, remaining - candidates[i])  # i not i+1: reuse allowed
            path.pop()
    bt(0, [], target)
    return result


def solve_n_queens(n: int) -> List[List[str]]:
    """
    LeetCode 51 — N-Queens (Hard).
    Place n queens on n x n board; no two attack each other.

    Time:  O(n!)
    Space: O(n)

    >>> len(solve_n_queens(4))
    2
    """
    cols: set = set()
    pos_diag: set = set()  # (r + c) constant
    neg_diag: set = set()  # (r - c) constant
    board = [['.' for _ in range(n)] for _ in range(n)]
    result = []

    def bt(row: int) -> None:
        if row == n:
            result.append(["".join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row+col) in pos_diag or (row-col) in neg_diag:
                continue
            cols.add(col); pos_diag.add(row+col); neg_diag.add(row-col)
            board[row][col] = 'Q'
            bt(row + 1)
            board[row][col] = '.'
            cols.remove(col); pos_diag.remove(row+col); neg_diag.remove(row-col)
    bt(0)
    return result


def word_search(board: List[List[str]], word: str) -> bool:
    """
    LeetCode 79 — Word Search.
    Find if word exists in grid using DFS.

    Time:  O(m x n x 4^L)  L = len(word)
    Space: O(L)

    >>> word_search([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "ABCCED")
    True
    """
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, idx: int) -> bool:
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False
        if board[r][c] != word[idx]:
            return False
        temp = board[r][c]
        board[r][c] = '#'  # mark visited
        found = (dfs(r+1,c,idx+1) or dfs(r-1,c,idx+1) or
                 dfs(r,c+1,idx+1) or dfs(r,c-1,idx+1))
        board[r][c] = temp  # restore
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    return False


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert len(solve_n_queens(4)) == 2
    assert word_search([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "ABCCED")
    print("All backtracking checks passed.")
