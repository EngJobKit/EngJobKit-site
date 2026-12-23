"""Tests for Evaluate Division. Answers are floats, so checker.py compares them with a tolerance.
Expected outputs come from solution.py, checked against brute(), which works out the ratio of
every pair of variables up front (Floyd-Warshall style).

Values in the generated tests are ratios of hidden powers of two, so every product along every
path is exact. The time-limited test defeats naive() below: a DFS that unmarks each variable as
it backs out, so that it explores every simple path. On a chain of diamonds, where each pair of
variables is linked to both variables of the next pair, the number of paths doubles with every
pair; a query between two separate groups makes it try them all. A visited set that stays
marked makes each query linear."""

import random
from collections import defaultdict

POWERS = (1, 2, 4, 8)


def facts(pairs, hidden):
    """Equations and values for the given pairs, consistent with the hidden values."""
    return [list(p) for p in pairs], [hidden[a] / hidden[b] for a, b in pairs]


def diamond_chain(layers, seed):
    """Variables x0, x1, ... in pairs (x0, x1), (x2, x3), ...; both of each pair are linked to
    both of the next. Then a separate pair y0, y1. Queries across the groups and along the
    chain."""
    rng = random.Random(seed)
    names = [f"x{i}" for i in range(2 * layers)] + ["y0", "y1"]
    hidden = {v: rng.choice(POWERS) for v in names}
    pairs = [
        (f"x{a}", f"x{b}")
        for k in range(layers - 1)
        for a in (2 * k, 2 * k + 1)
        for b in (2 * k + 2, 2 * k + 3)
    ]
    pairs.append(("y0", "y1"))
    rng.shuffle(pairs)
    pairs = [p if rng.random() < 0.5 else (p[1], p[0]) for p in pairs]
    equations, values = facts(pairs, hidden)
    last = f"x{2 * layers - 1}"
    queries = [["x0", last], [last, "x1"], ["y1", "y0"], ["x0", "y0"], ["y1", last], ["x5", "x5"]]
    return equations, values, queries


def chain(n, seed):
    """Variables v0 .. v(n-1), each linked to the next, in shuffled order."""
    rng = random.Random(seed)
    names = [f"v{i}" for i in range(n)]
    hidden = {v: rng.choice(POWERS) for v in names}
    pairs = [(names[i], names[i + 1]) for i in range(n - 1)]
    rng.shuffle(pairs)
    equations, values = facts(pairs, hidden)
    queries = [["v0", names[-1]], [names[-1], "v0"], [names[n // 2], "v1"], ["v3", "v3"]]
    return equations, values, queries


SHOWN = [
    {
        "name": "Example 1",
        "args": (
            [["x", "y"], ["y", "z"]],
            [4.0, 0.5],
            [["x", "z"], ["z", "x"], ["y", "y"], ["w", "w"]],
        ),
        "expect": [2.0, 0.5, 1.0, -1.0],
    },
    {
        "name": "Example 2",
        "args": (
            [["a1", "b1"], ["b1", "c1"], ["d1", "e1"]],
            [2.5, 4.0, 3.0],
            [["a1", "c1"], ["c1", "b1"], ["a1", "e1"], ["e1", "d1"]],
        ),
        "expect": [10.0, 0.25, -1.0, 1 / 3],
    },
    {
        "name": "Example 3",
        "args": ([["m", "n"], ["o", "n"], ["o", "p"]], [3.0, 1.5, 2.0], [["m", "p"], ["p", "o"]]),
        "expect": [4.0, 0.5],
    },
]

HIDDEN = [
    {
        "name": "one fact, both ways round",
        "args": ([["a", "b"]], [0.5], [["a", "b"], ["b", "a"]]),
        "expect": [0.5, 2.0],
    },
    {
        "name": "a known variable over itself",
        "args": ([["a", "b"]], [3.0], [["a", "a"], ["b", "b"]]),
        "expect": [1.0, 1.0],
    },
    {
        "name": "one variable unknown",
        "args": ([["a", "b"]], [3.0], [["a", "c"], ["c", "a"], ["c", "c"]]),
        "expect": [-1.0, -1.0, -1.0],
    },
    {
        "name": "a variable that only ever appears on the bottom",
        "args": ([["a", "z"], ["b", "z"]], [6.0, 2.0], [["a", "b"], ["z", "a"]]),
        "expect": [3.0, 1 / 6],
    },
    {
        "name": "a cycle of facts: every route agrees",
        "args": (
            [["p", "q"], ["q", "r"], ["r", "s"], ["p", "s"]],
            [2.0, 3.0, 0.5, 3.0],
            [["s", "p"], ["q", "s"], ["r", "p"]],
        ),
        "expect": [1 / 3, 1.5, 1 / 6],
    },
    {
        "name": "long names with digits",
        "args": (
            [["ab12", "cd34"], ["cd34", "e5"]],
            [1.5, 1.5],
            [["ab12", "e5"], ["e5", "ab12"]],
        ),
        "expect": [2.25, 1 / 2.25],
    },
    {
        "name": "three separate groups",
        "args": (
            [["a", "b"], ["c", "d"], ["e", "f"]],
            [2.0, 3.0, 4.0],
            [["a", "c"], ["d", "c"], ["b", "f"], ["f", "e"]],
        ),
        "expect": [-1.0, 1 / 3, -1.0, 0.25],
    },
    {
        "name": "a star: every query goes through the hub",
        "args": (
            [["h", "a"], ["h", "b"], ["c", "h"], ["d", "h"]],
            [2.0, 4.0, 8.0, 0.5],
            [["a", "b"], ["c", "d"], ["a", "c"], ["d", "b"]],
        ),
        "expect": [2.0, 16.0, 1 / 16, 2.0],
    },
    {"name": "a chain of 100 variables", "args": chain(100, 7)},
    {"name": "a chain of 12 diamonds", "args": diamond_chain(12, 8)},
    {
        "name": "a chain of 30 diamonds, and a query to another group",
        "args": diamond_chain(30, 9),
        "limit_ms": 500,
    },
]


def brute(equations, values, queries):
    """Fill in the ratio of every pair of variables: whenever i / k and k / j are known, so is
    i / j. Then look the queries up."""
    names = sorted({v for e in equations for v in e})
    known = {(v, v): 1.0 for v in names}
    for (a, b), value in zip(equations, values, strict=True):
        known[a, b] = value
        known[b, a] = 1 / value
    for k in names:
        for i in names:
            if (i, k) in known:
                for j in names:
                    if (k, j) in known and (i, j) not in known:
                        known[i, j] = known[i, k] * known[k, j]
    return [known.get((c, d), -1.0) for c, d in queries]


def naive(equations, values, queries):
    """DFS that unmarks each variable when it backs out, so it explores every simple path.
    Correct, but exponential when a query's answer is -1 and the graph has many cycles."""
    graph = defaultdict(dict)
    for (a, b), value in zip(equations, values, strict=True):
        graph[a][b] = value
        graph[b][a] = 1 / value
    on_path = set()

    def search(x, goal):
        if x == goal:
            return 1.0
        on_path.add(x)
        for y, x_over_y in graph[x].items():
            if y not in on_path:
                rest = search(y, goal)
                if rest != -1.0:
                    on_path.discard(x)
                    return x_over_y * rest
        on_path.discard(x)
        return -1.0

    return [search(c, d) if c in graph and d in graph else -1.0 for c, d in queries]


def random_cases(rng: random.Random):
    pool = ["a", "b", "c", "d", "e", "f", "g", "h"]
    for _ in range(250):
        names = rng.sample(pool, rng.randint(2, 7))
        hidden = {v: rng.choice(POWERS) for v in names}
        # A random forest: each variable after the first may link to an earlier one.
        pairs = {
            (names[i], names[rng.randrange(i)]) for i in range(1, len(names)) if rng.random() < 0.8
        }
        for _ in range(rng.randint(0, 3)):  # extra consistent facts: cycles
            pairs.add(tuple(rng.sample(names, 2)))
        pairs = sorted(pairs)
        if not pairs:
            pairs = [tuple(names[:2])]
        rng.shuffle(pairs)
        equations, values = facts(pairs, hidden)
        queries = [[rng.choice(pool), rng.choice(pool)] for _ in range(rng.randint(1, 6))]
        yield (equations, values, queries)
