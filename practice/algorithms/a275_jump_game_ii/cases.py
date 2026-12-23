"""Tests for Jump Game II. Expected outputs come from solution.py, checked against brute() (a BFS
over every jump)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 1, 4, 1, 1, 2, 1],), "expect": 2},
    {"name": "Example 2", "args": ([1, 1, 1, 1],), "expect": 3},
    {"name": "Example 3", "args": ([3, 4, 1, 1, 1, 1],), "expect": 2},
]


def one_short(n: int) -> list[int]:
    """A countdown in which every index before n - 2 jumps at most to index n - 2, whose 1
    reaches the end: 2 jumps. A DP that tries every jump does about n²/2 steps."""
    return [n - 2 - i for i in range(n - 2)] + [1, 0]


def long_jumps(n: int, seed: int) -> list[int]:
    """Index 0 can only step to index 1, and every other index jumps between n/2 and n steps, so
    most jumps run past the end: 3 jumps, and about n²/2 candidate jumps for a DP or BFS."""
    rng = random.Random(seed)
    return [1] + [rng.randint(n // 2, n) for _ in range(n - 1)]


HIDDEN = [
    {"name": "one element", "args": ([0],), "expect": 0},
    {"name": "two elements", "args": ([1, 0],), "expect": 1},
    {"name": "one jump lands exactly on the end", "args": ([4, 0, 0, 0, 0],), "expect": 1},
    {"name": "a jump far past the end", "args": ([100_000, 1],), "expect": 1},
    {"name": "the largest value is a trap", "args": ([3, 2, 0, 1, 0],), "expect": 2},
    {"name": "the furthest jump lands on a 0", "args": ([2, 5, 1, 0, 0, 0, 0],), "expect": 2},
    {"name": "zeros to jump over", "args": ([2, 0, 2, 0, 1],), "expect": 2},
    {"name": "the last value doesn't matter", "args": ([1, 1, 50],), "expect": 2},
    {"name": "all twos", "args": ([2, 2, 2, 2, 2, 2],), "expect": 3},
    {"name": "windows of different widths", "args": ([1, 3, 1, 1, 5, 1, 1, 1, 1, 1, 2],)},
    {"name": "2,000 ones", "args": ([1] * 2_000,), "expect": 1_999},
    {
        "name": "13,000 elements, every jump one short",
        "args": (one_short(13_000),),
        "limit_ms": 200,
    },
    {"name": "13,000 long jumps", "args": (long_jumps(13_000, 275),), "limit_ms": 200},
]


def brute(nums):
    """BFS from index 0 over every possible jump; the level of the last index is the answer."""
    n = len(nums)
    dist = [-1] * n
    dist[0] = 0
    queue = [0]
    for i in queue:  # the list grows as we go: a simple FIFO queue
        for j in range(i + 1, min(n, i + nums[i] + 1)):
            if dist[j] < 0:
                dist[j] = dist[i] + 1
                queue.append(j)
    return dist[-1]


def naive(nums):
    """The O(n²) DP the large tests must reject, at its fastest in Python: from the end, the
    fewest jumps from i is 1 + the smallest value among the indices it can land on, with the
    scan done by the built-in min()."""
    n = len(nums)
    fewest = [n] * n
    fewest[-1] = 0
    for i in range(n - 2, -1, -1):
        if nums[i]:
            fewest[i] = 1 + min(fewest[i + 1 : i + nums[i] + 1])
    return fewest[0]


def reachable(nums):
    reach = 0
    for i, jump in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + jump)
    return True


def random_cases(rng: random.Random):
    made = 0
    while made < 300:
        n = rng.randint(1, 12)
        nums = [rng.choice([0, 1, 1, 2, 2, 3, 4, 6]) for _ in range(n)]
        if reachable(nums):  # the problem promises the last index can be reached
            made += 1
            yield (nums,)
