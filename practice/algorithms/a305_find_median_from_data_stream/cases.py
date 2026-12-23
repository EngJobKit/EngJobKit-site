"""Tests for Find Median from Data Stream.

No test has a time limit. The plausible slow designs keep the numbers in a list: bisect.insort
keeps it sorted at O(n) per add, or findMedian sorts it. In Python both run in C (insort shifts
the list with one memmove, and sorting a list that is already sorted but for its last number is
one linear pass), so on the largest input that fits in a test, about 4,000 calls, insort is as
fast as the two heaps and sorting in place is only a few times slower. The large tests check
correctness, and the explanation says the interviewer expects O(log n) per add."""

import random


def calls(numbers, every=1):
    """addNum for each number, with findMedian after every `every` of them (and at the end)."""
    ops = [["MedianFinder"]]
    for i, num in enumerate(numbers, 1):
        ops.append(["addNum", num])
        if i % every == 0 or i == len(numbers):
            ops.append(["findMedian"])
    return ops


def random_calls(n, seed, low, high):
    """n random calls: findMedian once something has been added, about one call in three."""
    rng = random.Random(seed)
    ops, added = [["MedianFinder"]], 0
    for _ in range(n):
        if added and rng.random() < 0.35:
            ops.append(["findMedian"])
        else:
            ops.append(["addNum", rng.randint(low, high)])
            added += 1
    return ops


def median_at_the_edges():
    """Numbers that keep landing on one side of the median, then the other: blocks of large
    numbers, then small ones, so whole blocks must move between the halves."""
    numbers = []
    for block in range(6):
        sign = 1 if block % 2 == 0 else -1
        numbers += [sign * (1000 + 50 * block + i) for i in range(25)]
    return calls(numbers, every=5)


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["MedianFinder"],
            ["addNum", 7],
            ["findMedian"],
            ["addNum", 3],
            ["findMedian"],
            ["addNum", 10],
            ["findMedian"],
            ["addNum", 12],
            ["findMedian"],
        ],
        "expect": [None, None, 7.0, None, 5.0, None, 7.0, None, 8.5],
    },
    {
        "name": "Example 2",
        "ops": [
            ["MedianFinder"],
            ["addNum", -2],
            ["findMedian"],
            ["addNum", -5],
            ["findMedian"],
            ["addNum", -5],
            ["findMedian"],
            ["addNum", 0],
            ["findMedian"],
        ],
        "expect": [None, None, -2.0, None, -3.5, None, -5.0, None, -3.5],
    },
]

HIDDEN = [
    {
        "name": "one number",
        "ops": [["MedianFinder"], ["addNum", 42], ["findMedian"], ["findMedian"]],
        "expect": [None, None, 42.0, 42.0],
    },
    {
        "name": "two numbers average to a half",
        "ops": [["MedianFinder"], ["addNum", -1], ["addNum", 0], ["findMedian"]],
        "expect": [None, None, None, -0.5],
    },
    {"name": "all the same", "ops": calls([6] * 9)},
    {"name": "increasing", "ops": calls(list(range(1, 12)))},
    {"name": "decreasing", "ops": calls(list(range(11, 0, -1)))},
    {
        "name": "the extremes, alternating",
        "ops": calls([100_000, -100_000] * 5),
        "expect": [None] + [None, 100_000.0, None, 0.0] * 5,
    },
    {"name": "zeros among extremes", "ops": calls([0, 100_000, 0, -100_000, 0, 0, 100_000])},
    {"name": "duplicates around the middle", "ops": calls([5, 1, 5, 9, 5, 5, 2, 8, 5])},
    {"name": "blocks on alternate sides", "ops": median_at_the_edges()},
    {"name": "many medians, few numbers", "ops": calls([3, 1, 2], every=1) + [["findMedian"]] * 5},
    {"name": "200 random calls, small numbers", "ops": random_calls(200, 1, -5, 5)},
    {"name": "3,000 random calls", "ops": random_calls(3000, 2, -100_000, 100_000)},
    {
        "name": "2,000 numbers, one median at the end",
        "ops": calls(random.Random(3).choices(range(-100_000, 100_001), k=2000), every=2000),
    },
]


def random_cases(rng: random.Random):
    for _ in range(200):
        bound = rng.choice((1, 3, 10, 100_000))
        yield random_calls(rng.randint(1, 30), rng.random(), -bound, bound)


class Brute:
    """The numbers in a list, sorted when the median is asked for."""

    def __init__(self):
        self.nums = []

    def addNum(self, num):
        self.nums.append(num)

    def findMedian(self):
        nums = sorted(self.nums)
        n = len(nums)
        if n % 2:
            return float(nums[n // 2])
        return (nums[n // 2 - 1] + nums[n // 2]) / 2
