"""Tests for Sudoku Solver. The method fills `board` in place ("check": "arg0" in problem.json:
the test compares the board after the call). Puzzles are written as 81-character strings, row by
row, and every one has exactly one solution: count_solutions() checks that when this file loads.

The time-limited tests defeat naive(), which tries every digit in every empty cell and checks the
board only once it is full: 9^k boards for k empty cells. Any search that checks each digit as it
goes in passes them, including the common one that fills the cells in reading order; the
explanation says why the reference picks the most constrained cell instead."""

import random
from itertools import product


def board(text: str) -> list[list[str]]:
    """An 81-character string, row by row, as a 9 x 9 board."""
    return [list(text[r * 9 : r * 9 + 9]) for r in range(9)]


def blank(solution: str, keep) -> str:
    """The solution with "." in every cell i for which keep(i, digit) is false."""
    return "".join(d if keep(i, d) else "." for i, d in enumerate(solution))


EXAMPLE_1 = ".3..5....895.7....21...3.......2.583.62...9.1.7......67...8..3.6...92..7..1.6..48"
EXAMPLE_2 = "754968.328392174651.653487948739521669342.75851287.943341689527278153694965742381"
SOLVED_1 = "436958712895271364217643895149726583562834971378519426724185639683492157951367248"
SOLVED_2 = "754968132839217465126534879487395216693421758512876943341689527278153694965742381"
SOLVED_3 = "657932184983641527124758369215396478348127695796584231861473952479265813532819746"
SOLVED_4 = "831725469479186325265439871387641952512397648694258713946513287753862194128974536"
SOLVED_5 = "486512973572439816193867524247683195359124687861795342714358269625941738938276451"

# Minimal puzzles: removing any one more given would allow a second solution.
MINIMAL_22 = "..92....4...5..8.......13...1.7..5.....6....9.5.4.2.....2.....3......75....1.9.2."
MINIMAL_23A = "8...25....7..8...526.4...7......19...1.....4.6..2.....9...1....7.......4.2.....36"
MINIMAL_23B = "...9.2........15.7.2.....6....3...7...8.......965.....8...7...24....5.135..8.9..."
MINIMAL_23C = "...5...73.7....81.1......2.247.8...5...1...8.................696.5.4.....38.7...."
# 17 givens, the fewest any Sudoku with one solution can have.
GIVENS_17 = "....3.2....7.9....5.1...4....8..7.1....4...3........96.....1......8......3......."
EASY_36 = "...4.....36..718.5.7..9532...4.......3..2.9.7796.13482..7.4251..4...6..8..2.8.7.."

SHOWN = [
    {"name": "Example 1", "args": (board(EXAMPLE_1),), "expect": board(SOLVED_1)},
    {"name": "Example 2", "args": (board(EXAMPLE_2),), "expect": board(SOLVED_2)},
]

HIDDEN = [
    {"name": "already solved", "args": (board(SOLVED_3),), "expect": board(SOLVED_3)},
    {
        "name": "one row empty",
        "args": (board(blank(SOLVED_1, lambda i, d: i // 9 != 4)),),
        "expect": board(SOLVED_1),
    },
    {
        "name": "the middle box empty",
        "args": (board(blank(SOLVED_4, lambda i, d: not (3 <= i // 9 < 6 and 3 <= i % 9 < 6))),),
        "expect": board(SOLVED_4),
    },
    {
        "name": "every 9 missing",
        "args": (board(blank(SOLVED_5, lambda i, d: d != "9")),),
        "expect": board(SOLVED_5),
    },
    {"name": "36 givens", "args": (board(EASY_36),)},
    {"name": "23 givens", "args": (board(MINIMAL_23A),)},
    {"name": "23 givens, another", "args": (board(MINIMAL_23B),)},
    {"name": "23 givens, a third", "args": (board(MINIMAL_23C),)},
    {"name": "22 givens", "args": (board(MINIMAL_22),), "limit_ms": 1000},
    {"name": "17 givens", "args": (board(GIVENS_17),), "limit_ms": 1000},
]


def count_solutions(grid, stop=2):
    """How many solutions the board has, counting no further than `stop`. A separate solver from
    the reference (bitmasks, fewest options first), so the two check each other."""
    rows, cols, boxes, empty = [0] * 9, [0] * 9, [0] * 9, []
    for r in range(9):
        for c in range(9):
            b = r // 3 * 3 + c // 3
            if grid[r][c] == ".":
                empty.append((r, c, b))
                continue
            bit = 1 << int(grid[r][c])
            if (rows[r] | cols[c] | boxes[b]) & bit:
                return 0  # the givens already break a rule
            rows[r] |= bit
            cols[c] |= bit
            boxes[b] |= bit
    found = 0

    def search():
        nonlocal found
        if not empty:
            found += 1
            return
        sizes = [bin(~(rows[r] | cols[c] | boxes[b]) & 0x3FE).count("1") for r, c, b in empty]
        i = sizes.index(min(sizes))
        r, c, b = cell = empty.pop(i)
        free = ~(rows[r] | cols[c] | boxes[b]) & 0x3FE
        while free and found < stop:
            bit = free & -free
            free ^= bit
            rows[r], cols[c], boxes[b] = rows[r] | bit, cols[c] | bit, boxes[b] | bit
            search()
            rows[r], cols[c], boxes[b] = rows[r] ^ bit, cols[c] ^ bit, boxes[b] ^ bit
        empty.insert(i, cell)

    search()
    return found


for _case in SHOWN + HIDDEN:
    assert count_solutions(_case["args"][0]) == 1, _case["name"]


def fits(grid, r, c, d):
    """Can digit d go in cell (r, c)? Scans its row, column and box."""
    if any(grid[r][k] == d or grid[k][c] == d for k in range(9)):
        return False
    top, left = r // 3 * 3, c // 3 * 3
    return all(grid[top + i][left + j] != d for i in range(3) for j in range(3))


def brute(grid):
    """Fill the empty cells in reading order, checking each digit by scanning its row, column and
    box, and backtrack from dead ends."""
    grid = [row[:] for row in grid]
    empty = [(r, c) for r in range(9) for c in range(9) if grid[r][c] == "."]

    def fill(k):
        if k == len(empty):
            return True
        r, c = empty[k]
        for d in "123456789":
            if fits(grid, r, c, d):
                grid[r][c] = d
                if fill(k + 1):
                    return True
                grid[r][c] = "."
        return False

    fill(0)
    return grid


def naive(grid):
    """Every digit in every empty cell, with the rules checked only once the board is full."""
    empty = [(r, c) for r in range(9) for c in range(9) if grid[r][c] == "."]
    for digits in product("123456789", repeat=len(empty)):
        filled = [row[:] for row in grid]
        for (r, c), d in zip(empty, digits, strict=True):
            filled[r][c] = d
        units = [set(row) for row in filled]
        units += [{filled[r][c] for r in range(9)} for c in range(9)]
        units += [
            {filled[r][c] for r in range(t, t + 3) for c in range(s, s + 3)}
            for t in (0, 3, 6)
            for s in (0, 3, 6)
        ]
        if all(len(unit) == 9 for unit in units):
            return filled
    return grid


def random_cases(rng: random.Random):
    """Solved boards with their digits relabelled and some cells erased. Erased cells are put
    back, one at a time, until the puzzle has one solution again."""
    solved = [SOLVED_1, SOLVED_2, SOLVED_3, SOLVED_4, SOLVED_5]
    for _ in range(200):
        relabel = dict(zip("123456789", rng.sample("123456789", 9), strict=True))
        solution = board("".join(relabel[d] for d in rng.choice(solved)))
        if rng.random() < 0.5:
            solution = [list(col) for col in zip(*solution, strict=True)]  # transposed
        grid = [row[:] for row in solution]
        erased = rng.sample(range(81), rng.randint(1, 55))
        for i in erased:
            grid[i // 9][i % 9] = "."
        while count_solutions(grid) > 1:
            i = erased.pop()
            grid[i // 9][i % 9] = solution[i // 9][i % 9]
        yield (grid,)
