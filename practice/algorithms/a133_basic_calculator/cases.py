"""Tests for Basic Calculator. Expected outputs come from solution.py, checked against brute(),
which evaluates the innermost parentheses and writes the value back into the string."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("7 - 3 + 2",), "expect": 6},
    {"name": "Example 2", "args": ("10 - (4 - (2 + 1))",), "expect": 9},
    {"name": "Example 3", "args": ("-(3 - 5) + 12",), "expect": 14},
]


def random_tokens(rng: random.Random, depth: int, top: int = 30) -> list[str]:
    """The tokens of a random valid expression: up to four terms, each a number or (while depth
    allows) a parenthesized expression, sometimes with a unary minus in front of the first."""
    tokens: list[str] = []
    for k in range(rng.randint(1, 4)):
        if k:
            tokens.append(rng.choice("+-"))
        elif rng.random() < 0.3:
            tokens.append("-")
        if depth and rng.random() < 0.4:
            tokens += ["(", *random_tokens(rng, depth - 1, top), ")"]
        else:
            tokens.append(str(rng.randint(0, top)))
    return tokens


def spaced(rng: random.Random, tokens: list[str]) -> str:
    """Join tokens with no space, one space or two, at random."""
    return "".join(t + rng.choice(["", "", " ", "  "]) for t in tokens)


def deep(levels: int, middle_terms: int, seed: int) -> str:
    """A long flat sum nested inside `levels` groups, each opened with "(", "-(", "N - (" or
    "N + (". Scanning for each group's matching ")" rereads the whole middle at every level."""
    rng = random.Random(seed)
    opens, closes = [], []
    for _ in range(levels):
        opens.append(rng.choice(["(", "-(", f"{rng.randint(1, 99)} - (", f"{rng.randint(1, 9)}+("]))
        closes.append(rng.choice([")", f") - {rng.randint(1, 99)}", ")+7"]))
    middle = [str(rng.randint(0, 999))]
    for _ in range(middle_terms - 1):
        middle += [rng.choice(["+", "-"]), str(rng.randint(0, 999))]
    return "".join(opens) + spaced(rng, middle) + "".join(reversed(closes))


def many_groups(target_len: int, seed: int) -> str:
    """Random shallow expressions joined by + and - until the string is target_len long."""
    rng = random.Random(seed)
    tokens = random_tokens(rng, 3, 999)
    size = len(spaced(rng, tokens))
    while size < target_len:
        more = [rng.choice("+-"), "(", *random_tokens(rng, 3, 999), ")"]
        tokens += more
        size += len(spaced(rng, more))
    return spaced(rng, tokens)


HIDDEN = [
    {"name": "one number", "args": ("5",), "expect": 5},
    {"name": "the largest int, with spaces around it", "args": ("  2147483647 ",)},
    {"name": "down to the smallest int", "args": ("0 - 2147483647 - 1",), "expect": -2147483648},
    {"name": "unary minus at the start", "args": ("-8",), "expect": -8},
    {"name": "unary minus right after (", "args": ("1-(-2)",), "expect": 3},
    {"name": "minus is left-associative", "args": ("1-2-3-4-5",), "expect": -13},
    {"name": "minus before a group flips its signs", "args": ("2-(5-6)",), "expect": 3},
    {"name": "redundant parentheses", "args": ("(((7)))",), "expect": 7},
    {"name": "three unary minuses in a row of groups", "args": ("100 - (-(-(-50)))",)},
    {"name": "spaces inside a unary minus", "args": ("- (2 + 3) - ( 4 - 10 )",), "expect": 1},
    {"name": "multi-digit numbers", "args": ("1000000 - 999999 + (23 - 230)",)},
    {"name": "groups side by side", "args": ("12 - (34 + 5) - (6 - (7 - 89))",)},
    {"name": "answer is zero", "args": ("3 - (2) - 1",), "expect": 0},
    {"name": "about 90,000 characters of shallow groups", "args": (many_groups(90_000, 133),)},
    {
        "name": "1,000 nested groups around a long sum",
        "args": (deep(1000, 15_000, 1330),),
        "limit_ms": 500,
    },
]


def flat_value(expr: str) -> int:
    """Value of an expression without parentheses, where a number may be preceded by several
    signs ("1--3" after a negative value was written back): each "-" flips the sign."""
    total, sign, num, reading = 0, 1, 0, False
    for c in expr:
        if c.isdigit():
            num, reading = num * 10 + int(c), True
            continue
        if reading:
            total, sign, num, reading = total + sign * num, 1, 0, False
        if c == "-":
            sign = -sign
    return total + sign * num if reading else total


def brute(s):
    """Repeatedly evaluate the innermost group (the first ")" and the last "(" before it) and
    write its value back into the string. O(n) per group, so O(n²) overall."""
    s = s.replace(" ", "")
    while "(" in s:
        close = s.index(")")
        open_ = s.rindex("(", 0, close)
        s = s[:open_] + str(flat_value(s[open_ + 1 : close])) + s[close + 1 :]
    return flat_value(s)


def naive(s):
    """The common recursive approach that scans ahead for each group's matching ")" and then
    evaluates the text between them. Each level rescans everything inside it: O(n * depth)."""

    def evaluate(expr: str) -> int:
        total, sign, i = 0, 1, 0
        while i < len(expr):
            c = expr[i]
            if c.isdigit():
                j = i
                while j < len(expr) and expr[j].isdigit():
                    j += 1
                total += sign * int(expr[i:j])
                i = j
                continue
            if c in "+-":
                sign = 1 if c == "+" else -1
            elif c == "(":
                depth, j = 1, i + 1
                while depth:
                    depth += {"(": 1, ")": -1}.get(expr[j], 0)
                    j += 1
                total += sign * evaluate(expr[i + 1 : j - 1])
                i = j
                continue
            i += 1
        return total

    return evaluate(s)


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (spaced(rng, random_tokens(rng, rng.randint(0, 4))).strip() or "0",)
