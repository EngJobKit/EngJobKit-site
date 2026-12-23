"""Tests for Course Schedule II. Any order that respects every prerequisite is right, so
checker.py validates the answer rather than comparing it with the reference's. brute() (a
term-by-term simulation) cross-checks the reference on every small case and on random ones.

The time-limited tests defeat the obvious loop "find a course with nothing missing, take it,
repeat" (naive() below). Each search scans the courses from 0. In the first two, thousands of
low-numbered courses wait on the last course, so every search walks past all of them first; in the
third, a chain of 1,000 courses is released one course per search, after 9,000 free courses that
every later search walks past again. That is quadratic, while Kahn's algorithm only looks at the
courses each step unlocks. Courses in no pair cost nothing in the input, which keeps it small."""

import random


def ring(courses):
    """Pairs making the given courses a cycle: each must come before the next, and the last
    before the first."""
    return [[courses[(i + 1) % len(courses)], c] for i, c in enumerate(courses)]


def diamonds(layers):
    """Layers of two courses, (0, 1), (2, 3), ...: both courses of a layer are prerequisites of
    both courses of the next."""
    return [
        [a, b]
        for k in range(layers - 1)
        for b in (2 * k, 2 * k + 1)
        for a in (2 * k + 2, 2 * k + 3)
    ]


def shuffled(pairs, seed):
    out = list(pairs)
    random.Random(seed).shuffle(out)
    return out


def crowd(n, cycle=False):
    """Courses 0 .. n/2 - 1 all need the last course, n - 1. The courses in between need nothing.
    With cycle, course n - 1 also needs course n/2, which needs n - 1: those two never start."""
    half = n // 2
    pairs = [[c, n - 1] for c in range(half)]
    if cycle:
        pairs += [[n - 1, half], [half, n - 1]]
    return shuffled(pairs, n)


def chain_after_free(depth, free):
    """Courses 0 .. free - 1 need nothing. The other depth courses form a chain taken from the
    highest number down: course k needs k + 1."""
    n = free + depth
    return n, shuffled([[k, k + 1] for k in range(free, n - 1)], depth)


SHOWN = [
    {"name": "Example 1", "args": (3, [[0, 1], [2, 0]]), "expect": [1, 0, 2]},
    {
        "name": "Example 2",
        "args": (5, [[3, 0], [3, 1], [4, 3], [2, 1]]),
        "expect": [0, 1, 3, 2, 4],
    },
    {"name": "Example 3", "args": (4, [[1, 0], [2, 1], [3, 2], [1, 3]]), "expect": []},
]

HIDDEN = [
    {"name": "one course, no prerequisites", "args": (1, []), "expect": [0]},
    {"name": "no prerequisites at all", "args": (4, []), "expect": [0, 1, 2, 3]},
    {"name": "a course that needs itself", "args": (3, [[1, 1]]), "expect": []},
    {"name": "two courses need each other", "args": (2, [[0, 1], [1, 0]]), "expect": []},
    {
        "name": "a course that needs itself, mid-chain",
        "args": (4, [[1, 0], [2, 1], [2, 2], [3, 2]]),
        "expect": [],
    },
    {
        "name": "the order runs from the highest course down",
        "args": (8, shuffled([[k, k + 1] for k in range(7)], 1)),
        "expect": [7, 6, 5, 4, 3, 2, 1, 0],
    },
    {
        "name": "one course needs all the others",
        "args": (6, [[0, c] for c in range(1, 6)]),
    },
    {
        "name": "many courses share one prerequisite",
        "args": (6, [[c, 5] for c in range(5)]),
    },
    {
        "name": "the cycle is out of reach of course 0",
        "args": (6, [[1, 0], [2, 1], *ring([3, 4, 5])]),
        "expect": [],
    },
    {
        "name": "routes meet without a cycle",
        "args": (12, shuffled(diamonds(6), 2)),
    },
    {
        "name": "the last pair closes a cycle through every course",
        "args": (7, [[k + 1, k] for k in range(6)] + [[0, 6]]),
        "expect": [],
    },
    {
        "name": "1,000 courses in one chain",
        "args": (1000, shuffled([[k + 1, k] for k in range(999)], 3)),
    },
    {
        "name": "10,000 courses: the first half all wait for the last course",
        "args": (10_000, crowd(10_000)),
        "limit_ms": 500,
    },
    {
        "name": "10,000 courses: the same, and the last course is on a cycle",
        "args": (10_000, crowd(10_000, cycle=True)),
        "expect": [],
        "limit_ms": 500,
    },
    {
        "name": "9,000 free courses, then a chain of 1,000",
        "args": chain_after_free(1000, 9000),
        "limit_ms": 500,
    },
]


def brute(numCourses, prerequisites):
    """Simulate the terms: each term, take every course whose prerequisites have all been taken.
    Stop when a term takes nothing; the courses taken form an order if they are all of them."""
    needs = [set() for _ in range(numCourses)]
    for a, b in prerequisites:
        needs[a].add(b)
    order, taken = [], set()
    while True:
        term = [c for c in range(numCourses) if c not in taken and needs[c] <= taken]
        if not term:
            return order if len(order) == numCourses else []
        order += term
        taken.update(term)


def naive(numCourses, prerequisites):
    """The loop a first attempt writes: scan for a course with nothing missing, take it, and
    scan again from the start. Correct, but each scan is O(V), so O(V²) in all."""
    unlocks = [[] for _ in range(numCourses)]
    missing = [0] * numCourses
    for a, b in prerequisites:
        unlocks[b].append(a)
        missing[a] += 1
    taken = [False] * numCourses
    order = []
    for _ in range(numCourses):
        course = next((c for c in range(numCourses) if not taken[c] and missing[c] == 0), None)
        if course is None:
            return []
        taken[course] = True
        order.append(course)
        for nxt in unlocks[course]:
            missing[nxt] -= 1
    return order


def random_dag(rng, n, m):
    """m distinct pairs on n courses, all agreeing with a hidden random order, so no cycle."""
    rank = list(range(n))
    rng.shuffle(rank)
    pairs = set()
    while len(pairs) < m:
        a, b = rng.sample(range(n), 2)
        if rank[a] < rank[b]:
            a, b = b, a
        pairs.add((a, b))  # b comes before a in the hidden order
    out = [list(p) for p in sorted(pairs)]
    rng.shuffle(out)
    return out


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 8)
        pairs = random_dag(rng, n, rng.randint(0, min(12, n * (n - 1) // 2))) if n > 1 else []
        r = rng.random()
        if r < 0.25 and pairs:  # one pair also the other way round: a sure cycle
            a, b = rng.choice(pairs)
            pairs.append([b, a])
        elif r < 0.45 and n > 1:  # one more pair in a random direction: sometimes a cycle
            a, b = rng.sample(range(n), 2)
            if [a, b] not in pairs:
                pairs.append([a, b])
        elif r < 0.55:  # a course that needs itself
            x = rng.randrange(n)
            pairs.append([x, x])
        rng.shuffle(pairs)
        yield (n, pairs)
