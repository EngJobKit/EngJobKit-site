"""Tests for Evaluate Reverse Polish Notation. Expected outputs come from solution.py, checked
against brute(), which reduces the leftmost operator again and again.

The time-limited tests put every number before every operator (or a deep stack under a long
chain), so the leftmost operator is always far from the start and brute() scans for it each
time: O(n²)."""

import random

SHOWN = [
    {"name": "Example 1", "args": (["7", "2", "3", "*", "-"],), "expect": 1},
    {
        "name": "Example 2",
        "args": (["6", "2", "+", "5", "3", "-", "*", "4", "/"],),
        "expect": 4,
    },
    {"name": "Example 3", "args": (["-17", "5", "/"],), "expect": -3},
]

OPS = ("+", "-", "*", "/")
BOUND = 10**6  # random expressions keep every value this small, far inside 32 bits
WEIGHT = {"+": 3, "-": 3, "*": 2, "/": 1}


def combine(a: int, b: int, op: str) -> int:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    return int(a / b)  # truncates toward zero; exact for values this small


def fill(shape: str, rng: random.Random, top: int = 200) -> list[str]:
    """Turn a shape such as "nnono" (n: a number from -top to top, o: an operator) into tokens,
    choosing each operator so that no value leaves [-BOUND, BOUND] and nothing divides by zero."""
    tokens, stack = [], []
    for kind in shape:
        if kind == "n":
            x = rng.randint(-top, top)
            tokens.append(str(x))
            stack.append(x)
            continue
        b, a = stack.pop(), stack.pop()
        # One of + and - always fits, since |a| and |b| are at most BOUND.
        allowed = [op for op in OPS if (op != "/" or b != 0) and abs(combine(a, b, op)) <= BOUND]
        # Division often gives 0 or ±1, so it is picked less often: the answers stay varied.
        op = rng.choices(allowed, [WEIGHT[op] for op in allowed])[0]
        tokens.append(op)
        stack.append(combine(a, b, op))
    return tokens


def all_numbers_first(count: int) -> str:
    """count numbers, then count - 1 operators: the expression nests to the right, and the
    leftmost operator is always behind every number still unused."""
    return "n" * count + "o" * (count - 1)


def deep_then_chain(depth: int, chain: int) -> str:
    """depth numbers wait at the bottom while a chain of "number, operator" pairs works on the
    top, then the operators that finish off the waiting numbers."""
    return "n" * depth + "no" * chain + "o" * (depth - 1)


HIDDEN = [
    {"name": "a single number", "args": (["42"],), "expect": 42},
    {"name": "a single negative number", "args": (["-8"],), "expect": -8},
    {"name": "subtraction keeps its order", "args": (["3", "10", "-"],), "expect": -7},
    {"name": "division keeps its order", "args": (["4", "20", "/"],), "expect": 0},
    {"name": "minus a negative number", "args": (["5", "-3", "-"],), "expect": 8},
    {"name": "both operands negative", "args": (["-7", "-2", "/"],), "expect": 3},
    {"name": "negative divisor truncates toward zero", "args": (["7", "-2", "/"],), "expect": -3},
    {"name": "zero divided by a negative", "args": (["0", "-5", "/"],), "expect": 0},
    {
        "name": "left-deep chain",
        "args": (["1", "2", "+", "3", "*", "4", "-", "5", "/"],),
        "expect": 1,
    },
    {
        "name": "right-deep: every number first",
        "args": (["2", "3", "4", "5", "+", "*", "-"],),
        "expect": -25,
    },
    {
        "name": "close to the 32-bit limit",
        "args": (["-200", "200", "*", "200", "*", "200", "*", "-200", "-"],),
        "expect": -1_599_999_800,
    },
    {"name": "301 random tokens", "args": (fill("n" + "no" * 150, random.Random(126)),)},
    {
        "name": "20,001 tokens, every number before every operator",
        "args": (fill(all_numbers_first(10_001), random.Random(1260), top=20),),
        "limit_ms": 500,
    },
    {
        "name": "19,999 tokens, a deep stack under a long chain",
        "args": (fill(deep_then_chain(5_000, 5_000), random.Random(1261), top=20),),
        "limit_ms": 500,
    },
]


def brute(tokens):
    """Find the leftmost operator; the two tokens before it are numbers, its operands. Replace
    the three tokens with the value and repeat until one token is left."""
    tokens = list(tokens)
    while len(tokens) > 1:
        i = next(i for i, t in enumerate(tokens) if t in OPS)
        value = combine(int(tokens[i - 2]), int(tokens[i - 1]), tokens[i])
        tokens[i - 2 : i + 1] = [str(value)]
    return int(tokens[0])


def random_shape(rng: random.Random, numbers: int) -> str:
    """A random valid shape: an operator may come whenever two values are waiting."""
    shape, waiting, left = [], 0, numbers
    while left or waiting > 1:
        if left and (waiting < 2 or rng.random() < 0.5):
            shape.append("n")
            waiting += 1
            left -= 1
        else:
            shape.append("o")
            waiting -= 1
    return "".join(shape)


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (fill(random_shape(rng, rng.randint(1, 8)), rng),)
