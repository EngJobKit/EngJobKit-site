"""Tests for Valid Palindrome. Expected outputs come from solution.py, checked against brute().

No test has a time limit: cleaning the string and comparing it with its reverse is O(n) too, so no
limit can tell it from the two-pointer walk (what the interviewer wants is the O(1) extra space).
The large inputs check correctness only."""

import random
import string

SHOWN = [
    {"name": "Example 1", "args": ("Was it a car, or a cat, I saw?",), "expect": True},
    {"name": "Example 2", "args": ("Top 10 pot",), "expect": False},
    {"name": "Example 3", "args": ("?! ",), "expect": True},
]

COUNTED = string.ascii_lowercase + string.digits
IGNORED = " ,.!?:;-'_"  # no quote or backslash, which JSON would escape


def noisy_palindrome(counted: int, seed: int, broken: bool) -> str:
    """A palindrome of `counted` letters and digits in random case, with punctuation and spaces
    scattered through it. broken: change the character just left of the middle, so a walk from
    both ends only finds the mismatch at the very end."""
    rng = random.Random(seed)
    half = [rng.choice(COUNTED) for _ in range(counted // 2)]
    core = half + half[::-1]
    if broken and half:
        i = len(half) - 1
        core[i] = "z" if core[i] != "z" else "y"
    out = []
    for c in core:
        while rng.random() < 0.3:
            out.append(rng.choice(IGNORED))
        out.append(c.upper() if rng.random() < 0.5 else c)
    return "".join(out)


HIDDEN = [
    {"name": "one letter", "args": ("a",), "expect": True},
    {"name": "one punctuation mark", "args": (".",), "expect": True},
    {"name": "only spaces", "args": ("     ",), "expect": True},
    {"name": "a digit and a letter 32 codes apart", "args": ("0P",), "expect": False},
    {"name": "digits count", "args": ("1a2",), "expect": False},
    {"name": "a palindrome of digits", "args": ("12 3:21",), "expect": True},
    {"name": "mixed case", "args": ("RaceCar",), "expect": True},
    {"name": "underscore doesn't count", "args": ("ab_a",), "expect": True},
    {"name": "punctuation at both ends", "args": ("--abba!!",), "expect": True},
    {"name": "one letter among punctuation", "args": ("!?x?!.",), "expect": True},
    {"name": "differs only in the middle pair", "args": ("ab,c d.ba",), "expect": False},
    {"name": "differs at the ends", "args": ("xabay",), "expect": False},
    {
        "name": "60,000 letters and digits, a palindrome",
        "args": (noisy_palindrome(60_000, 107, False),),
    },
    {
        "name": "60,000 letters and digits, broken in the middle",
        "args": (noisy_palindrome(60_000, 108, True),),
    },
]


def brute(s):
    kept = [c.lower() for c in s if c.isalnum()]
    return kept == kept[::-1]


def random_cases(rng: random.Random):
    for _ in range(150):  # anything goes: mostly not palindromes
        yield ("".join(rng.choice("aAbB1 ,.") for _ in range(rng.randint(1, 10))),)
    for _ in range(150):  # palindromes, possibly with one character changed
        s = noisy_palindrome(rng.randint(0, 8), rng.randrange(10**6), rng.random() < 0.4)
        yield (s or " ",)
