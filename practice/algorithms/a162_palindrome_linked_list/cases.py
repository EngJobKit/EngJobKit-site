"""Tests for Palindrome Linked List. The list is written as plain values and the method returns a
bool. Copying the values into an array also passes: the time limits reject the O(n²) walk to each
mirror node, but no test can see the extra memory."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 7, 7, 3],), "expect": True},
    {"name": "Example 2", "args": ([2, 5, 0, 5, 2],), "expect": True},
    {"name": "Example 3", "args": ([1, 4, 2, 1],), "expect": False},
]

_rng = random.Random(162)
_half = [_rng.randint(0, 9) for _ in range(10_000)]
EVEN_PALINDROME = _half + _half[::-1]
ODD_PALINDROME = _half + [7] + _half[::-1]
# Differs only in the central pair: a scan from the outside finds it last.
MIDDLE_MISMATCH = _half + [(_half[-1] + 1) % 10] + _half[-2::-1]

HIDDEN = [
    {"name": "one node", "args": ([8],), "expect": True},
    {"name": "two equal nodes", "args": ([4, 4],), "expect": True},
    {"name": "two different nodes", "args": ([4, 5],), "expect": False},
    {"name": "three nodes, palindrome", "args": ([6, 1, 6],), "expect": True},
    {"name": "three nodes, not a palindrome", "args": ([6, 6, 1],), "expect": False},
    {"name": "ends differ", "args": ([1, 2, 2, 3],), "expect": False},
    {"name": "only the central pair differs", "args": ([1, 2, 3, 4, 2, 1],), "expect": False},
    {"name": "all values equal", "args": ([9, 9, 9, 9, 9],), "expect": True},
    {"name": "zeros", "args": ([0, 0, 0, 0],), "expect": True},
    {"name": "rises then falls", "args": ([1, 2, 3, 4, 3, 2, 1],), "expect": True},
    {"name": "20,000 nodes, a palindrome", "args": (EVEN_PALINDROME,), "limit_ms": 500},
    {"name": "20,001 nodes, a palindrome", "args": (ODD_PALINDROME,), "limit_ms": 500},
    {
        "name": "20,000 nodes, only the central pair differs",
        "args": (MIDDLE_MISMATCH,),
        "limit_ms": 500,
    },
]


def brute(values):
    return values == values[::-1]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values):
    """The O(n²) approach the large tests reject: compare each node of the first half with its
    mirror, found by walking from the head."""
    head = None
    for v in reversed(values):
        head = _Node(v, head)
    n, node = len(values), head
    for i in range(n // 2):
        mirror = head
        for _ in range(n - 1 - i):
            mirror = mirror.next
        if node.val != mirror.val:
            return False
        node = node.next
    return True


def random_cases(rng: random.Random):
    for n in range(1, 13):
        for _ in range(10):  # random lists: rarely palindromes
            yield ([rng.randint(0, 2) for _ in range(n)],)
        for _ in range(8):  # palindromes, some with one value changed
            half = [rng.randint(0, 9) for _ in range(n // 2)]
            values = half + [rng.randint(0, 9)] * (n % 2) + half[::-1]
            if rng.random() < 0.5:
                values[rng.randrange(n)] = rng.randint(0, 9)
            yield (values,)
