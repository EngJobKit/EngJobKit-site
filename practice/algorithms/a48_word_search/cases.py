"""Tests for Word Search.

The time-limited tests defeat brute(), which walks every path of len(word) cells and compares
the spelling only at the end: an 8 x 8 board has millions of 12-cell paths, while checking each
letter on the way ends almost every walk at its first or second cell.

The worst case of the reference itself is exponential too (a board of one repeated letter), so
the boards with few distinct letters are kept small."""

import random


def grid(*rows):
    return [list(row) for row in rows]


CART = grid("CART", "ONES", "DEBU")


def random_board(rng, rows, cols, letters):
    return [[rng.choice(letters) for _ in range(cols)] for _ in range(rows)]


def random_walk(rng, board, r, c, length):
    """The letters along a random walk from (r, c) that never reuses a cell. It ends early if it
    gets stuck."""
    seen, letters = {(r, c)}, [board[r][c]]
    while len(letters) < length:
        steps = [
            (nr, nc)
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))
            if 0 <= nr < len(board) and 0 <= nc < len(board[0]) and (nr, nc) not in seen
        ]
        if not steps:
            break
        r, c = rng.choice(steps)
        seen.add((r, c))
        letters.append(board[r][c])
    return "".join(letters)


ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXY"  # no Z, so a word with a Z is never on a board


def starts_in_last_cell(seed):
    """An 8 x 8 board and a 12-letter word that can only start in the bottom-right corner."""
    rng = random.Random(seed)
    board = random_board(rng, 8, 8, ALPHABET)
    board[7][7] = "Z"
    word = ""
    while len(word) < 12:
        word = random_walk(rng, board, 7, 7, 12)
    return board, word


def last_letter_missing(seed):
    """An 8 x 8 board and a 12-letter word whose first 11 letters are there and the last isn't."""
    rng = random.Random(seed)
    board = random_board(rng, 8, 8, ALPHABET)
    word = ""
    while len(word) < 11:
        word = random_walk(rng, board, 3, 3, 11)
    return board, word + "Z"


SHOWN = [
    {"name": "Example 1", "args": (CART, "CANES"), "expect": True},
    {"name": "Example 2", "args": (CART, "ERE"), "expect": False},
    {"name": "Example 3", "args": (CART, "TEA"), "expect": False},
]

HIDDEN = [
    {"name": "one cell, the right letter", "args": (grid("Q"), "Q"), "expect": True},
    {"name": "one cell, the wrong letter", "args": (grid("Q"), "R"), "expect": False},
    {"name": "one cell, a longer word", "args": (grid("Q"), "QQ"), "expect": False},
    {"name": "right to left in one row", "args": (grid("TRAIN"), "NIART"), "expect": True},
    {"name": "upwards in one column", "args": (grid("P", "O", "T", "S"), "STOP"), "expect": True},
    {"name": "the edges don't wrap round", "args": (grid("AXB", "XXX", "CXX"), "AB")},
    {"name": "rows don't run on", "args": (grid("XXA", "BXX"), "AB"), "expect": False},
    {"name": "a cell from a failed walk", "args": (grid("BE", "EE", "FX"), "BEEEF")},
    {"name": "the last letter is missing", "args": (CART, "CODEBUSY"), "expect": False},
    {"name": "round the edge of the board", "args": (CART, "CODEBUSTRA"), "expect": True},
    {"name": "every cell used", "args": (grid("ABCD", "HGFE", "IJKL", "PONM"), "PONMLKJIHGFEDCBA")},
    {"name": "one letter too many", "args": (grid("AA", "AA"), "AAAAA"), "expect": False},
    {"name": "many false starts", "args": (grid("AAAAB", "AAAAA", "AAAAA", "BAAAA"), "AAAAAABB")},
    {"name": "8 x 8, all but the last letter", "args": last_letter_missing(48), "limit_ms": 500},
    {"name": "8 x 8, starts in the corner", "args": starts_in_last_cell(49), "limit_ms": 500},
]


def brute(board, word):
    """Walk every path of len(word) cells, then compare the letters."""
    rows, cols = len(board), len(board[0])
    path = []

    def walk(r, c):
        if not (0 <= r < rows and 0 <= c < cols) or (r, c) in path:
            return False
        path.append((r, c))
        if len(path) == len(word):
            found = "".join(board[r][c] for r, c in path) == word
        else:
            found = walk(r + 1, c) or walk(r - 1, c) or walk(r, c + 1) or walk(r, c - 1)
        path.pop()
        return found

    return any(walk(r, c) for r in range(rows) for c in range(cols))


def random_cases(rng: random.Random):
    for _ in range(400):
        letters = rng.choice(("AB", "ABC", "ABCDE"))
        board = random_board(rng, rng.randint(1, 4), rng.randint(1, 4), letters)
        r, c = rng.randrange(len(board)), rng.randrange(len(board[0]))
        word = random_walk(rng, board, r, c, rng.randint(1, 8))
        if rng.random() < 0.5:  # change one letter: usually the word isn't there any more
            i = rng.randrange(len(word))
            word = word[:i] + rng.choice(letters) + word[i + 1 :]
        yield (board, word)
