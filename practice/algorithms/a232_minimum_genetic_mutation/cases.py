"""Tests for Minimum Genetic Mutation. Expected outputs come from solution.py, checked against
brute(), which compares every pair of genes to build the graph and then runs a plain BFS.

The time-limited tests use the 4,096 genes whose first six letters are anything and whose last two
are "AA": a dense graph in which every gene is reachable from AAAAAAAA. They defeat naive() below,
a BFS that finds each gene's neighbors by comparing it with every gene not reached yet: O(N²)
comparisons, a couple of seconds here, against a few milliseconds for generating the 24 possible
mutations of each gene."""

import itertools
import random
from collections import deque


def six_free(seed):
    """Every gene of the form ??????AA, shuffled."""
    genes = ["".join(t) + "AA" for t in itertools.product("ACGT", repeat=6)]
    random.Random(seed).shuffle(genes)
    return genes


def long_chain(steps):
    """Start from AAAAAAAA; step i moves the letter at position i % 8 one place along A, C, G,
    T. A position changes again only eight steps later and never goes back, so two genes more
    than one step apart differ in at least two places: the only route is the whole chain."""
    gene = list("AAAAAAAA")
    out = ["AAAAAAAA"]
    for i in range(steps):
        gene[i % 8] = "ACGT"["ACGT".index(gene[i % 8]) + 1]
        out.append("".join(gene))
    return out


CHAIN = long_chain(24)
CHAIN_BANK = CHAIN[1:]
random.Random(3).shuffle(CHAIN_BANK)

SHOWN = [
    {
        "name": "Example 1",
        "args": ("AAAACCCC", "AAAACCGG", ["AAAACCCG", "AAAACCGG", "AAAACCCT"]),
        "expect": 2,
    },
    {
        "name": "Example 2",
        "args": ("GATTACAA", "GCTTACAT", ["GATTACAT", "GCTTACAA", "GCTTACAT", "TATTACAA"]),
        "expect": 2,
    },
    {
        "name": "Example 3",
        "args": ("CCCCCCCC", "CCCCGGGG", ["CCCCGCCC", "CCCCGGCC", "CCCCGGGG"]),
        "expect": -1,
    },
    {"name": "Example 4", "args": ("AAAAAAAA", "AAAAAAAT", ["AAAAAAAC"]), "expect": -1},
]

HIDDEN = [
    {"name": "start equals end, empty bank", "args": ("ACGTACGT", "ACGTACGT", []), "expect": 0},
    {
        "name": "start equals end, in the bank",
        "args": ("TTTTAAAA", "TTTTAAAA", ["TTTTAAAA"]),
        "expect": 0,
    },
    {"name": "empty bank", "args": ("AAAAAAAA", "AAAAAAAC", []), "expect": -1},
    {"name": "one mutation", "args": ("AAAAAAAA", "GAAAAAAA", ["GAAAAAAA"]), "expect": 1},
    {
        "name": "the start gene is in the bank too",
        "args": ("ACCCCCCA", "ACCCCCCT", ["ACCCCCCA", "ACCCCCCG", "ACCCCCCT"]),
        "expect": 1,
    },
    {
        "name": "two letters to change, but only a detour gets there",
        "args": (
            "AAAAAAAA",
            "CCAAAAAA",
            ["AAAAAAAG", "CAAAAAAG", "CCAAAAAG", "CCAAAAAA"],
        ),
        "expect": 4,
    },
    {
        "name": "a valid gene one mutation from the end, out of reach",
        "args": ("AAAAAAAA", "TTTTTTTT", ["AAAAAAAT", "TTTTTTTA", "TTTTTTTT"]),
        "expect": -1,
    },
    {
        "name": "one direct mutation beats a longer route",
        "args": ("ACGTACGT", "ACGTACGA", ["CCGTACGT", "CCGTACGA", "ACGTACGA"]),
        "expect": 1,
    },
    {"name": "a chain of 24 mutations", "args": (CHAIN[0], CHAIN[-1], CHAIN_BANK), "expect": 24},
    {
        "name": "4,096 genes, the end as far away as possible",
        "args": ("AAAAAAAA", "TTTTTTAA", six_free(1)),
        "expect": 6,
        "limit_ms": 500,
    },
    {
        "name": "4,097 genes, the end unreachable",
        "args": ("AAAAAAAA", "TTTTTTTT", six_free(2) + ["TTTTTTTT"]),
        "expect": -1,
        "limit_ms": 500,
    },
]


def one_apart(a, b):
    return sum(x != y for x, y in zip(a, b, strict=True)) == 1


def brute(startGene, endGene, bank):
    """Join every pair of valid genes one mutation apart, then BFS from startGene."""
    if startGene == endGene:
        return 0
    if endGene not in bank:
        return -1
    genes = [startGene] + [g for g in bank if g != startGene]
    dist = {startGene: 0}
    queue = deque([startGene])
    while queue:
        g = queue.popleft()
        for h in genes:
            if h not in dist and one_apart(g, h):
                dist[h] = dist[g] + 1
                queue.append(h)
    return dist.get(endGene, -1)


def naive(startGene, endGene, bank):
    """BFS that finds each gene's neighbors by comparing it with every gene not reached yet
    (with a C-speed letter comparison). Correct, but O(N²) comparisons."""
    if startGene == endGene:
        return 0
    left = set(bank)
    if endGene not in left:
        return -1
    left.discard(startGene)
    queue = deque([(startGene, 0)])
    while queue:
        gene, steps = queue.popleft()
        for other in list(left):
            if sum(map(str.__ne__, gene, other)) == 1:
                if other == endGene:
                    return steps + 1
                left.remove(other)
                queue.append((other, steps + 1))
    return -1


def random_cases(rng: random.Random):
    for _ in range(250):
        free = rng.randint(1, 3)  # how many leading positions vary
        letters = "ACGT"[: rng.randint(2, 4)]
        tail = "".join(rng.choice("ACGT") for _ in range(8 - free))
        possible = ["".join(t) + tail for t in itertools.product(letters, repeat=free)]
        start, end = rng.choice(possible), rng.choice(possible)
        bank = rng.sample(possible, rng.randint(0, min(10, len(possible))))
        if rng.random() < 0.7 and end not in bank:
            bank.append(end)
        rng.shuffle(bank)
        yield (start, end, bank)
