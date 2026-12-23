"""Tests for N-Queens. The boards may come back in any order ("compare": "unordered" in
problem.json); the rows inside each board are top to bottom.

n only goes up to 9, so every value of n is tested. The time-limited tests defeat naive(), which
tries every column in every row and checks each board only when it is complete: 8^8 = 16.8
million boards for n = 8 and 387 million for n = 9. brute(), which checks the diagonals of the
n! column permutations, takes about 0.2 s at n = 9 and would pass; the explanation says why an
interviewer still wants the pruned search."""

from itertools import combinations, permutations, product


def draw(cols):
    """The board with a queen in column cols[r] of each row r."""
    n = len(cols)
    return ["." * c + "Q" + "." * (n - c - 1) for c in cols]


SHOWN = [
    {
        "name": "Example 1",
        "args": (6,),
        "expect": [
            [".Q....", "...Q..", ".....Q", "Q.....", "..Q...", "....Q."],
            ["..Q...", ".....Q", ".Q....", "....Q.", "Q.....", "...Q.."],
            ["...Q..", "Q.....", "....Q.", ".Q....", ".....Q", "..Q..."],
            ["....Q.", "..Q...", "Q.....", ".....Q", "...Q..", ".Q...."],
        ],
    },
    {"name": "Example 2", "args": (3,), "expect": []},
]

HIDDEN = [
    {"name": "one square", "args": (1,), "expect": [["Q"]]},
    {"name": "2 x 2 has no placement", "args": (2,), "expect": []},
    {
        "name": "4 x 4",
        "args": (4,),
        "expect": [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]],
    },
    {"name": "5 x 5, ten placements", "args": (5,)},
    {"name": "7 x 7, forty placements", "args": (7,)},
    {"name": "8 x 8, 92 placements", "args": (8,), "limit_ms": 500},
    {"name": "9 x 9, 352 placements", "args": (9,), "limit_ms": 500},
]


def brute(n):
    """One queen per row and per column means the columns are a permutation of range(n); keep
    the permutations where no two queens share a diagonal."""
    boards = []
    for cols in permutations(range(n)):
        if all(abs(cols[a] - cols[b]) != b - a for a, b in combinations(range(n), 2)):
            boards.append(draw(cols))
    return boards


def naive(n):
    """The plainest search: any column in every row (n^n boards), checked once complete."""
    boards = []
    for cols in product(range(n), repeat=n):
        if all(
            cols[a] != cols[b] and abs(cols[a] - cols[b]) != b - a
            for a, b in combinations(range(n), 2)
        ):
            boards.append(draw(cols))
    return boards


def random_cases(rng):
    """There are only nine inputs; check the small ones against brute() again."""
    for n in range(1, 9):
        yield (n,)
