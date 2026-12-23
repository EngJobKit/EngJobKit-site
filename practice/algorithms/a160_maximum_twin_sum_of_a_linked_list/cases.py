"""Tests for Maximum Twin Sum of a Linked List. The list is written as plain values and the method
returns an int. Copying the values into an array also passes: the time limits reject the O(n²)
walk to each twin, but no test can see the extra memory."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 8, 2, 6],), "expect": 10},
    {"name": "Example 2", "args": ([7, 1, 1, 4, 2, 5],), "expect": 12},
    {"name": "Example 3", "args": ([9, 9],), "expect": 18},
]

_rng = random.Random(160)
MIDDLE_PAIR = [_rng.randint(1, 99) for _ in range(20_000)]
MIDDLE_PAIR[9_999] = MIDDLE_PAIR[10_000] = 1000  # the best pair is the last one a scan reaches
OUTER_PAIR = [_rng.randint(1, 99) for _ in range(20_000)]
OUTER_PAIR[0] = OUTER_PAIR[-1] = 1000

HIDDEN = [
    {"name": "two different values", "args": ([1, 100_000],), "expect": 100_001},
    {"name": "all values equal", "args": ([4, 4, 4, 4, 4, 4],), "expect": 8},
    {"name": "best pair on the outside", "args": ([50, 1, 2, 3, 4, 50],), "expect": 100},
    {"name": "best pair in the middle", "args": ([1, 2, 30, 30, 2, 1],), "expect": 60},
    {"name": "every pair sums the same", "args": ([1, 2, 3, 4, 5, 6, 7, 8],), "expect": 9},
    {
        "name": "the largest value has a small twin",
        "args": ([100, 1, 60, 60, 1, 1],),
        "expect": 120,
    },
    {"name": "maximum values", "args": ([100_000] * 4,), "expect": 200_000},
    {"name": "100 nodes", "args": ([(i * 37) % 101 + 1 for i in range(100)],)},
    {"name": "20,000 nodes, best pair in the middle", "args": (MIDDLE_PAIR,), "limit_ms": 500},
    {"name": "20,000 nodes, best pair on the outside", "args": (OUTER_PAIR,), "limit_ms": 500},
]


def brute(values):
    n = len(values)
    return max(values[i] + values[n - 1 - i] for i in range(n // 2))


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values):
    """The O(n²) approach the large tests reject: for each node in the first half, walk from the
    head to its twin."""
    head = None
    for v in reversed(values):
        head = _Node(v, head)
    n, best, node = len(values), 0, head
    for i in range(n // 2):
        twin = head
        for _ in range(n - 1 - i):
            twin = twin.next
        best = max(best, node.val + twin.val)
        node = node.next
    return best


def random_cases(rng: random.Random):
    for half in range(1, 8):
        for _ in range(30):
            yield ([rng.randint(1, 20) for _ in range(2 * half)],)
