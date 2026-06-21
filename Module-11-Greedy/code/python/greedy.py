"""
Greedy Algorithm Patterns
Module 11 — Greedy

Covers: Interval problems, Jump Game, Gas Station, Partition Labels
"""

from typing import List


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """
    LeetCode 56 — Merge Intervals.

    Time:  O(n log n)
    Space: O(n)

    >>> merge_intervals([[1,3],[2,6],[8,10],[15,18]])
    [[1, 6], [8, 10], [15, 18]]
    """
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def insert_interval(
    intervals: List[List[int]], new_interval: List[int]
) -> List[List[int]]:
    """
    LeetCode 57 — Insert Interval.

    Time:  O(n)
    Space: O(n)

    >>> insert_interval([[1,3],[6,9]], [2,5])
    [[1, 5], [6, 9]]
    """
    result = []
    i, n = 0, len(intervals)

    # All intervals before new_interval
    while i < n and intervals[i][1] < new_interval[0]:
        result.append(intervals[i])
        i += 1

    # Merge overlapping intervals
    while i < n and intervals[i][0] <= new_interval[1]:
        new_interval[0] = min(new_interval[0], intervals[i][0])
        new_interval[1] = max(new_interval[1], intervals[i][1])
        i += 1
    result.append(new_interval)

    # All intervals after new_interval
    while i < n:
        result.append(intervals[i])
        i += 1
    return result


def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """
    LeetCode 435 — Non-overlapping Intervals.
    Minimum removals to make non-overlapping.
    Greedy: keep intervals with earliest end time.

    Time:  O(n log n)
    Space: O(1)

    >>> erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])
    1
    """
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    end = intervals[0][1]
    count = 0
    for start, e in intervals[1:]:
        if start < end:
            count += 1  # overlap: remove current (has later end)
        else:
            end = e
    return count


def can_jump(nums: List[int]) -> bool:
    """
    LeetCode 55 — Jump Game.
    Can you reach the last index?
    Track the farthest reachable index.

    Time:  O(n)
    Space: O(1)

    >>> can_jump([2,3,1,1,4])
    True
    >>> can_jump([3,2,1,0,4])
    False
    """
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + jump)
    return True


def jump_game_ii(nums: List[int]) -> int:
    """
    LeetCode 45 — Jump Game II.
    Minimum jumps to reach last index.
    BFS-like greedy: expand levels.

    Time:  O(n)
    Space: O(1)

    >>> jump_game_ii([2,3,1,1,4])
    2
    """
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps


def gas_station(gas: List[int], cost: List[int]) -> int:
    """
    LeetCode 134 — Gas Station.
    If total gas >= total cost, a solution exists.
    Greedy: if running total goes negative, reset start.

    Time:  O(n)
    Space: O(1)

    >>> gas_station([1,2,3,4,5],[3,4,5,1,2])
    3
    """
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            tank = 0
            start = i + 1
    return start


def partition_labels(s: str) -> List[int]:
    """
    LeetCode 763 — Partition Labels.
    Partition string so each character appears in at most one part.
    Greedy: extend current partition to last occurrence of each char.

    Time:  O(n)
    Space: O(1)

    >>> partition_labels("ababcbacadefegdehijhklij")
    [9, 7, 8]
    """
    last = {ch: i for i, ch in enumerate(s)}
    result = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            result.append(end - start + 1)
            start = i + 1
    return result


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    assert can_jump([2,3,1,1,4]) == True
    assert can_jump([3,2,1,0,4]) == False
    assert jump_game_ii([2,3,1,1,4]) == 2
    assert gas_station([1,2,3,4,5],[3,4,5,1,2]) == 3
    assert partition_labels("ababcbacadefegdehijhklij") == [9,7,8]
    print("All greedy checks passed.")
