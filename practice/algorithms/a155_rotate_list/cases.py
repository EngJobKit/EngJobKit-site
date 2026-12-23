"""Tests for Rotate List. The list is written as plain values; the method returns the new head,
read back as a list ("result": "listnode"). k can be far larger than the list."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([10, 20, 30, 40, 50], 2), "expect": [40, 50, 10, 20, 30]},
    {"name": "Example 2", "args": ([6, 7, 8], 7), "expect": [8, 6, 7]},
    {"name": "Example 3", "args": ([], 3), "expect": []},
]


def long_list(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]


HIDDEN = [
    {"name": "k = 0", "args": ([1, 2, 3], 0), "expect": [1, 2, 3]},
    {"name": "empty list, k = 0", "args": ([], 0), "expect": []},
    {"name": "k = 1", "args": ([1, 2, 3, 4, 5], 1), "expect": [5, 1, 2, 3, 4]},
    {"name": "k equals the length", "args": ([1, 2, 3, 4], 4), "expect": [1, 2, 3, 4]},
    {"name": "k one less than the length", "args": ([1, 2, 3, 4], 3), "expect": [2, 3, 4, 1]},
    {"name": "one node, large k", "args": ([9], 1_000_000), "expect": [9]},
    {"name": "two nodes, odd k", "args": ([1, 2], 3), "expect": [2, 1]},
    {"name": "repeated values", "args": ([5, 5, 1, 5], 2), "expect": [1, 5, 5, 5]},
    {"name": "k = 2,000,000,000", "args": ([1, 2, 3], 2_000_000_000), "expect": [2, 3, 1]},
    {"name": "1,000 nodes, huge k", "args": (list(range(1000)), 1_999_999_999)},
    {"name": "25,000 nodes, k = 12,345", "args": (long_list(25_000, 155), 12_345), "limit_ms": 500},
    {
        "name": "25,000 nodes, k = 1,999,999,999",
        "args": (long_list(25_000, 156), 1_999_999_999),
        "limit_ms": 500,
    },
]


def brute(values, k):
    if not values:
        return []
    k %= len(values)
    return values[len(values) - k :] + values[: len(values) - k]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values, k):
    """The O(n²) approach the large tests must reject: rotate one step at a time, k mod n times,
    each step walking to the second-to-last node to move the last node to the front. (Without
    the mod it would be hopeless for k = 2 * 10^9 at any size.)"""
    head = None
    for v in reversed(values):
        head = _Node(v, head)
    if head is None or head.next is None:
        return values
    for _ in range(k % len(values)):
        before = head
        while before.next.next:
            before = before.next
        last, before.next = before.next, None
        last.next, head = head, last
    out, node = [], head
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(10):
        for _ in range(20):
            k = rng.choice([rng.randint(0, 2 * n + 2), rng.randint(0, 2 * 10**9)])
            yield ([rng.randint(-9, 9) for _ in range(n)], k)
