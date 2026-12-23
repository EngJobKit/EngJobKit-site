"""Tests for Find the Difference of Two Arrays. The values inside each of the two lists may come
in any order, but the two lists may not trade places ("compare": "validator", see checker.py).
Expected outputs come from solution.py, checked against brute(). With at most 1,000 values per
array even the O(n · m) scan is fast, so no test has a time limit: the large ones check
correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 2, 3, 4], [3, 4, 5]), "expect": [[1, 2], [5]]},
    {"name": "Example 2", "args": ([7, 7, 8, 9], [8, 8, 9, 10, 10]), "expect": [[7], [10]]},
    {"name": "Example 3", "args": ([0, -1], [-1, 0, 0]), "expect": [[], []]},
]


def overlapping(n: int, seed: int) -> tuple[list[int], list[int]]:
    """Two arrays of n values each from -1000..1000, with repeats and a partial overlap."""
    rng = random.Random(seed)
    return (
        [rng.randint(-1000, 400) for _ in range(n)],
        [rng.randint(-400, 1000) for _ in range(n)],
    )


def same_values(n: int, seed: int) -> tuple[list[int], list[int]]:
    """Two arrays holding the same 300 values, each value repeated, in different orders."""
    rng = random.Random(seed)
    values = rng.sample(range(-1000, 1001), 300)
    nums1 = values + [rng.choice(values) for _ in range(n - 300)]
    nums2 = values + [rng.choice(values) for _ in range(n - 300)]
    rng.shuffle(nums1)
    rng.shuffle(nums2)
    return nums1, nums2


HIDDEN = [
    {"name": "one equal value each", "args": ([5], [5]), "expect": [[], []]},
    {"name": "one different value each", "args": ([5], [6]), "expect": [[5], [6]]},
    {"name": "nothing shared", "args": ([1, 2], [3]), "expect": [[1, 2], [3]]},
    {"name": "nums1 inside nums2", "args": ([1, 2], [1, 2, 3]), "expect": [[], [3]]},
    {"name": "nums2 inside nums1", "args": ([1, 2, 3], [2]), "expect": [[1, 3], []]},
    {"name": "one value repeated on both sides", "args": ([4, 4, 4], [4]), "expect": [[], []]},
    {"name": "a repeated value only in nums1", "args": ([1, 1, 1, 2], [2, 2]), "expect": [[1], []]},
    {"name": "negatives and zero", "args": ([-3, 0, 3], [3, -3, -1]), "expect": [[0], [-1]]},
    {"name": "the extreme values", "args": ([-1000, 1000], [1000]), "expect": [[-1000], []]},
    {"name": "1,000 values each, partly shared", "args": overlapping(1000, 82)},
    {
        "name": "1,000 values each, nothing shared",
        "args": (list(range(-1000, 0)), list(range(1000, 0, -1))),
    },
    {"name": "1,000 values each, the same values", "args": same_values(1000, 83)},
]


def brute(nums1, nums2):
    """Scan the other array for each value, and the answer so far to skip repeats."""

    def only_in(a, b):
        out = []
        for x in a:
            if x not in b and x not in out:
                out.append(x)
        return out

    return [only_in(nums1, nums2), only_in(nums2, nums1)]


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (
            [rng.randint(-5, 5) for _ in range(rng.randint(1, 8))],
            [rng.randint(-5, 5) for _ in range(rng.randint(1, 8))],
        )
