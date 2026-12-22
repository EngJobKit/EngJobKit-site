"""Tests for Word Search II. The answer is a list of words in any order ("compare": "unordered"
in problem.json).

The time-limited tests are boards that are mostly A's, with thousands of words that begin with
AAAA. naive() (Word Search once per word) repeats the same walks over the A's for every word. In
the second test the words A, AA, ... up to twelve A's are on the board as well: a trie search
that keeps the words it has found goes on walking every path of up to twelve A's, about 1.5
million steps instead of 4,000."""

import random

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def grid(*rows):
    return [list(row) for row in rows]


STAR = grid("STAR", "ONEK", "LIPS")


def random_board(rng, rows, cols, letters):
    return [[rng.choice(letters) for _ in range(cols)] for _ in range(rows)]


def random_walk(rng, board, length):
    """The letters along a random walk that never reuses a cell. It ends early if it gets
    stuck."""
    rows, cols = len(board), len(board[0])
    r, c = rng.randrange(rows), rng.randrange(cols)
    seen, letters = {(r, c)}, [board[r][c]]
    while len(letters) < length:
        steps = [
            (r + dr, c + dc)
            for dr, dc in STEPS
            if 0 <= r + dr < rows and 0 <= c + dc < cols and (r + dr, c + dc) not in seen
        ]
        if not steps:
            break
        r, c = rng.choice(steps)
        seen.add((r, c))
        letters.append(board[r][c])
    return "".join(letters)


def varied(seed, rows, cols, letters, on_board, others):
    """A random board, `on_board` walks on it and `others` random words."""
    rng = random.Random(seed)
    board = random_board(rng, rows, cols, letters)
    words = {random_walk(rng, board, rng.randint(3, 8)) for _ in range(on_board)}
    words |= {"".join(rng.choices(letters, k=rng.randint(3, 8))) for _ in range(others)}
    words = sorted(words)
    rng.shuffle(words)
    return board, words


def mostly_a(seed, size, count, runs):
    """A board of A's with every other letter on it once, no two of them touching, and `count`
    words such as AAAAKQDAA, with three different letters in a row, which therefore aren't there.
    With `runs`, the words A, AA, ... up to twelve A's too."""
    rng = random.Random(seed)
    board = [["A"] * size for _ in range(size)]
    apart = [(r, c) for r in range(size) for c in range(size) if (r + c) % 2]
    for letter, (r, c) in zip("BCDEFGHIJKLMNOPQRSTUVWXYZ", rng.sample(apart, 25), strict=True):
        board[r][c] = letter
    words = set()
    while len(words) < count:
        words.add("AAAA" + "".join(rng.sample("BCDEFGHIJKLMNOPQRSTUVWXYZ", 3)) + "AA")
    words = sorted(words) + ["A" * n for n in range(1, 13) if runs]
    rng.shuffle(words)
    return board, words


SHOWN = [
    {
        "name": "Example 1",
        "args": (STAR, ["STAR", "LINE", "LINEAR", "LINEN"]),
        "expect": ["STAR", "LINE", "LINEAR"],
    },
    {
        "name": "Example 2",
        "args": (grid("NO", "ON"), ["ON", "NOON", "NONO"]),
        "expect": ["ON", "NONO"],
    },
]

HIDDEN = [
    {"name": "one cell, one word", "args": (grid("A"), ["A"]), "expect": ["A"]},
    {"name": "one cell, nothing found", "args": (grid("A"), ["B", "AA", "AB"]), "expect": []},
    {
        "name": "every beginning of a word is a word",
        "args": (grid("CARTS"), ["CARTS", "CA", "CAR", "C", "CART"]),
        "expect": ["C", "CA", "CAR", "CART", "CARTS"],
    },
    {
        "name": "the long word is missing, its beginning isn't",
        "args": (STAR, ["STARE", "STARS", "STAR", "LINK", "LIN"]),
        "expect": ["STAR", "LIN"],
    },
    {
        "name": "words that share an ending",
        "args": (STAR, ["PINE", "LINE", "TINE", "KNEE", "SPINE"]),
        "expect": ["PINE", "LINE", "SPINE"],
    },
    {
        "name": "the same cells in different orders",
        "args": (grid("AB", "BA"), ["AB", "BA", "ABA", "BAB", "ABAB", "BABA", "ABABA", "ABBA"]),
        "expect": ["AB", "BA", "ABA", "BAB", "ABAB", "BABA"],
    },
    {
        "name": "a cell from a failed walk",
        "args": (grid("BE", "EE", "FX"), ["BEEEF", "FEEB", "BEEF", "FEEEX"]),
    },
    {
        "name": "the edges don't wrap round",
        "args": (grid("AXB", "XXX", "CXX"), ["AB", "AC", "BA", "XXXX"]),
        "expect": ["XXXX"],
    },
    {
        "name": "every cell used",
        "args": (grid("ABCD", "HGFE", "IJKL"), ["ABCDEFGHIJKL", "LKJIHGFEDCBA", "ABGHIJKLEDCF"]),
    },
    {
        "name": "one row, found in both directions",
        "args": (grid("STEPS"), ["PETS", "STEP", "PEST"]),
    },
    {"name": "random 6 x 6, two letters", "args": varied(54, 6, 6, "AB", 60, 60)},
    {"name": "random 10 x 10, many words", "args": varied(55, 10, 10, "AEINRST", 200, 200)},
    {
        "name": "4,000 words that share a beginning",
        "args": mostly_a(51, 12, 4000, runs=False),
        "limit_ms": 500,
    },
    {
        "name": "found words must not be searched again",
        "args": mostly_a(52, 12, 4000, runs=True),
        "limit_ms": 500,
    },
]


def spelled(board, word):
    """Every walk that spells `word`, built one letter at a time, as lists of cells."""
    cells = [(r, c) for r in range(len(board)) for c in range(len(board[0]))]
    walks = [[(r, c)] for r, c in cells if board[r][c] == word[0]]
    for letter in word[1:]:
        walks = [
            [*walk, (r, c)]
            for walk in walks
            for r, c in ((walk[-1][0] + dr, walk[-1][1] + dc) for dr, dc in STEPS)
            if (r, c) in cells and (r, c) not in walk and board[r][c] == letter
        ]
    return walks


def brute(board, words):
    """The words that at least one walk spells."""
    return [word for word in words if spelled(board, word)]


def naive(board, words):
    """Word Search, run once for each word."""
    rows, cols = len(board), len(board[0])

    def search(r, c, word, k):
        if board[r][c] != word[k]:
            return False
        if k == len(word) - 1:
            return True
        board[r][c] = "#"
        found = False
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and search(nr, nc, word, k + 1):
                found = True
                break
        board[r][c] = word[k]
        return found

    return [
        word
        for word in words
        if any(search(r, c, word, 0) for r in range(rows) for c in range(cols))
    ]


def random_cases(rng: random.Random):
    for _ in range(300):
        letters = rng.choice(("AB", "ABC", "ABCDE"))
        board = random_board(rng, rng.randint(1, 4), rng.randint(1, 4), letters)
        words = {random_walk(rng, board, rng.randint(1, 6)) for _ in range(rng.randint(0, 8))}
        words |= {"".join(rng.choices(letters, k=rng.randint(1, 6))) for _ in range(8)}
        words = sorted(words)
        rng.shuffle(words)
        yield (board, words)
