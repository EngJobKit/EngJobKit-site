"""Tests for Text Justification. Expected outputs come from solution.py, checked against brute(),
which packs lines by trying each word and spreads the spaces one at a time.

Every approach is a linear simulation (there is no slow algorithm to reject), so no test has a
time limit: they check correctness only."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": (["The", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog."], 16),
        "expect": ["The  quick brown", "fox  jumps  over", "the lazy dog.   "],
    },
    {
        "name": "Example 2",
        "args": (["Keep", "it", "simple,", "but", "never", "simplistic."], 12),
        "expect": ["Keep      it", "simple,  but", "never       ", "simplistic. "],
    },
    {
        "name": "Example 3",
        "args": (["to", "be", "or", "not", "to", "be"], 14),
        "expect": ["to  be  or not", "to be         "],
    },
]

LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.,;:!?'-"


def random_words(n: int, max_len: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["".join(rng.choice(LETTERS) for _ in range(rng.randint(1, max_len))) for _ in range(n)]


HIDDEN = [
    {"name": "one word, as wide as the line", "args": (["hello"], 5), "expect": ["hello"]},
    {"name": "one short word", "args": (["hi"], 6), "expect": ["hi    "]},
    {"name": "width 1", "args": (["a", "b", "c"], 1), "expect": ["a", "b", "c"]},
    {
        "name": "every word on its own line",
        "args": (["abc", "de", "fghij"], 5),
        "expect": ["abc  ", "de   ", "fghij"],
    },
    {
        "name": "everything fits on the last line",
        "args": (["a", "b", "c"], 10),
        "expect": ["a b c     "],
    },
    {
        "name": "a line that fits exactly",
        "args": (["ab", "cd", "ef", "g"], 8),
        "expect": ["ab cd ef", "g       "],
    },
    {
        "name": "one extra space over five gaps",
        "args": (["a", "b", "c", "d", "e", "f", "g"], 12),
        "expect": ["a  b c d e f", "g           "],
    },
    {
        "name": "a full-width word in the middle",
        "args": (["ab", "cdefgh", "ij"], 6),
        "expect": ["ab    ", "cdefgh", "ij    "],
    },
    {
        "name": "punctuation",
        "args": (["Hello,", "world!", "How's", "it", "going?", "Fine."], 15),
    },
    {
        "name": "a long last line with one word",
        "args": (["short", "words", "then", "averyveryverylongword"], 21),
    },
    {"name": "300 words up to 20 letters, width 100", "args": (random_words(300, 20, 72), 100)},
    {"name": "300 words up to 20 letters, width 20", "args": (random_words(300, 20, 73), 20)},
    {"name": "300 one-letter words, width 100", "args": (random_words(300, 1, 74), 100)},
    {"name": "300 words up to 5 letters, width 37", "args": (random_words(300, 5, 75), 37)},
]


def brute(words, maxWidth):
    # Pack: a word joins the current line if the line, joined with single spaces, still fits.
    lines, current = [], []
    for word in words:
        if current and len(" ".join([*current, word])) > maxWidth:
            lines.append(current)
            current = []
        current.append(word)
    lines.append(current)

    out = []
    for index, line in enumerate(lines):
        if index == len(lines) - 1 or len(line) == 1:
            out.append(" ".join(line).ljust(maxWidth))
            continue
        # Start with one space per gap, then add one space at a time, left to right, wrapping.
        gaps = [" "] * (len(line) - 1)
        total = sum(len(w) for w in line) + len(gaps)
        k = 0
        while total < maxWidth:
            gaps[k] += " "
            total += 1
            k = (k + 1) % len(gaps)
        out.append("".join(w + g for w, g in zip(line, [*gaps, ""], strict=True)))
    return out


def random_cases(rng: random.Random):
    for _ in range(300):
        words = [
            "".join(rng.choice("abc.,") for _ in range(rng.randint(1, 6)))
            for _ in range(rng.randint(1, 12))
        ]
        longest = max(len(w) for w in words)
        yield (words, rng.randint(longest, longest + 12))
