"""Tests for Convert Sorted Array to Binary Search Tree. The runner writes the returned tree back
in level order. Many trees are right, so checker.py checks the rules instead of comparing with
the reference: the in-order walk must give back nums, and every node must be height-balanced.

There is no time-limited test: the slicing version (nums[:mid] at every level) is O(n log n)
against O(n), and for 10^4 values both take a few milliseconds, so the large inputs check
correctness only."""

import random
from collections import deque

SHOWN = [
    {
        "name": "Example 1",
        "args": ([-6, -2, 0, 5, 11],),
        "expect": [0, -6, 5, None, -2, None, 11],
    },
    {"name": "Example 2", "args": ([4, 8],), "expect": [4, None, 8]},
    {
        "name": "Example 3",
        "args": ([3, 9, 12, 15, 20, 31, 40],),
        "expect": [15, 9, 31, 3, 12, 20, 40],
    },
]

HIDDEN = [
    {"name": "one value", "args": ([7],), "expect": [7]},
    {"name": "three values", "args": ([-1, 0, 1],)},
    {"name": "four values", "args": ([10, 20, 30, 40],)},
    {"name": "smallest and largest values", "args": ([-10_000, 0, 10_000],)},
    {"name": "negative values only", "args": ([-90, -70, -50, -31, -30, -2],)},
    {"name": "15 values: a perfect tree", "args": (list(range(1, 16)),)},
    {"name": "16 values: one more than perfect", "args": (list(range(1, 17)),)},
    {"name": "100 consecutive values", "args": (list(range(-50, 50)),)},
    {
        "name": "1,000 values",
        "args": (sorted(random.Random(185).sample(range(-10_000, 10_001), 1000)),),
    },
    {"name": "10,000 values", "args": (list(range(10_000)),)},
]


def level_order(root):
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node[0])
        queue.append(node[1])
        queue.append(node[2])
    while out and out[-1] is None:
        out.pop()
    return out


def brute(nums):
    """A different right answer from the reference's: the upper middle as the root. The build
    checks the reference's tree with checker.py, whatever this returns."""

    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi + 1) // 2
        return [nums[mid], build(lo, mid - 1), build(mid + 1, hi)]

    return level_order(build(0, len(nums) - 1))


def random_cases(rng: random.Random):
    for n in range(1, 41):
        for _ in range(4):
            yield (sorted(rng.sample(range(-10_000, 10_001), n)),)
    for _ in range(40):
        yield (sorted(rng.sample(range(-10_000, 10_001), rng.randint(41, 300))),)
