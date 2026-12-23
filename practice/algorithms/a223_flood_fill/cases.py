"""Tests for Flood Fill. Expected outputs come from solution.py, checked against brute() (grow
the filled area one sweep of the whole image at a time until it stops growing) on every case and
on random ones.

There is no time-limited test: any fill that visits each cell of the region once is O(m * n),
and nothing slower is a natural way to write it. The big regions are a solid 30 x 30 block (a
recursive fill goes at most 900 calls deep) and a comb (a tree, so the recursion stays about a
hundred calls deep); both fit the browser's Java and C++ call stacks."""

import random


def rows(*lines):
    """["110", "012"] -> [[1, 1, 0], [0, 1, 2]]: small images are easier to read as text."""
    return [[int(ch) for ch in line] for line in lines]


def filled(m, n, value):
    return [[value] * n for _ in range(m)]


def snake(n):
    """A winding region of 1s on a background of 0s: full rows joined at alternate ends."""
    image = filled(n, n, 0)
    for r in range(0, n, 2):
        image[r] = [1] * n
        if r + 1 < n:
            image[r + 1][n - 1 if r % 4 == 0 else 0] = 1
    return image


def rings(n):
    """Concentric squares of colours 0, 1, 2, 0, 1, 2, ... from the outside in."""
    return [[min(r, c, n - 1 - r, n - 1 - c) % 3 for c in range(n)] for r in range(n)]


def comb(n):
    """A comb of colour 7 (a top row with a tooth down every other column) between columns of
    colour 3."""
    image = filled(n, n, 3)
    image[0] = [7] * n
    for c in range(0, n, 2):
        for r in range(1, n):
            image[r][c] = 7
    return image


def random_image(seed, m, n, colours):
    rng = random.Random(seed)
    return [[rng.randrange(colours) for _ in range(n)] for _ in range(m)]


SHOWN = [
    {
        "name": "Example 1",
        "args": (rows("3301", "3031", "3331"), 0, 1, 5),
        "expect": [[5, 5, 0, 1], [5, 0, 5, 1], [5, 5, 5, 1]],
    },
    {"name": "Example 2", "args": (rows("20", "02"), 0, 0, 7), "expect": [[7, 0], [0, 2]]},
    {"name": "Example 3", "args": (rows("44", "41"), 1, 0, 4), "expect": [[4, 4], [4, 1]]},
]

HIDDEN = [
    {"name": "one pixel", "args": ([[0]], 0, 0, 3), "expect": [[3]]},
    {"name": "one pixel, same colour", "args": ([[5]], 0, 0, 5), "expect": [[5]]},
    {"name": "one row", "args": (rows("11211"), 0, 0, 9), "expect": [[9, 9, 2, 1, 1]]},
    {"name": "one column", "args": (rows("2", "2", "2", "0"), 2, 0, 6)},
    {"name": "a region of one pixel", "args": (rows("111", "121", "111"), 1, 1, 0)},
    {
        "name": "the new colour is already a neighbour's colour",
        "args": (rows("112", "122", "111"), 0, 0, 2),
        "expect": filled(3, 3, 2),
    },
    {"name": "the largest colour value", "args": (rows("010", "000"), 1, 2, 65535)},
    {"name": "start in the bottom-right corner", "args": (rows("0011", "0111", "1111"), 2, 3, 4)},
    {"name": "one colour everywhere, 30 x 30", "args": (filled(30, 30, 8), 17, 4, 1)},
    {"name": "a winding region", "args": (snake(25), 24, 24, 2)},
    {"name": "rings, starting in the middle", "args": (rings(11), 5, 5, 9)},
    {"name": "rings, starting on the outside", "args": (rings(11), 0, 10, 9)},
    {"name": "random 10 x 10, three colours", "args": (random_image(223, 10, 10, 3), 4, 6, 5)},
    {"name": "random 20 x 20, two colours", "args": (random_image(224, 20, 20, 2), 0, 0, 1)},
    {"name": "a comb, 50 x 50", "args": (comb(50), 49, 48, 0)},
]


def brute(image, sr, sc, color):
    """Mark the start pixel, then sweep the whole image again and again, marking every pixel of
    the start colour next to a marked one, until a sweep marks nothing. Recolour what's marked."""
    m, n = len(image), len(image[0])
    start = image[sr][sc]
    marked = {(sr, sc)}
    grew = True
    while grew:
        grew = False
        for r in range(m):
            for c in range(n):
                if image[r][c] != start or (r, c) in marked:
                    continue
                if any(p in marked for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))):
                    marked.add((r, c))
                    grew = True
    out = [row[:] for row in image]
    for r, c in marked:
        out[r][c] = color
    return out


def random_cases(rng: random.Random):
    for _ in range(250):
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        colours = rng.choice((1, 2, 3))
        image = [[rng.randrange(colours) for _ in range(n)] for _ in range(m)]
        yield (image, rng.randrange(m), rng.randrange(n), rng.randrange(colours + 1))
