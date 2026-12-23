"""Tests for Backspace String Compare. Expected outputs come from solution.py, checked against
brute(), which types both texts with a stack.

No test has a time limit: the stack version is O(n) too, so no limit can tell it from the
backwards walk (what the interviewer wants is the O(1) extra space). The large inputs check
correctness only."""

import random
import string


def keystrokes(text: str, rng: random.Random) -> str:
    """Keys that type `text`, with random detours: letters typed and then deleted, and extra
    backspaces pressed while the box is empty."""
    keys = []
    if rng.random() < 0.5:
        keys.append("#" * rng.randint(1, 3))  # backspace in an empty box
    for ch in text:
        while rng.random() < 0.3:
            detour = rng.randint(1, 3)
            keys.append("".join(rng.choice(string.ascii_lowercase) for _ in range(detour)))
            keys.append("#" * detour)
        keys.append(ch)
    return "".join(keys)


def long_pair(n: int, seed: int, same: bool) -> tuple[str, str]:
    """Two different keystroke strings for one random text of n letters. same=False changes the
    text's first letter in t, so the backwards walk only finds the difference at the very end."""
    rng = random.Random(seed)
    text = "".join(rng.choice(string.ascii_lowercase) for _ in range(n))
    other = text if same else ("b" if text[0] == "a" else "a") + text[1:]
    return keystrokes(text, rng), keystrokes(other, rng)


SHOWN = [
    {"name": "Example 1", "args": ("cat#r", "car"), "expect": True},
    {"name": "Example 2", "args": ("go##od", "o#d"), "expect": False},
    {"name": "Example 3", "args": ("#a#", "b##"), "expect": True},
]

HIDDEN = [
    {"name": "one letter each, equal", "args": ("a", "a"), "expect": True},
    {"name": "one letter each, different", "args": ("a", "b"), "expect": False},
    {"name": "only backspaces", "args": ("###", "#"), "expect": True},
    {"name": "everything deleted vs a letter", "args": ("ab##", "c"), "expect": False},
    {"name": "different lengths, same text", "args": ("ab#", "a"), "expect": True},
    {"name": "one text runs out first", "args": ("a", "ba"), "expect": False},
    {"name": "the other text runs out first", "args": ("xb", "b"), "expect": False},
    {"name": "same letters, different order", "args": ("a#b", "b#a"), "expect": False},
    {"name": "backspaces pile up", "args": ("abc###d", "d"), "expect": True},
    {
        "name": "a backspace deletes a backspace's survivor",
        "args": ("xa#b", "xc##xb"),
        "expect": True,
    },
    {"name": "differs in the first letter", "args": ("pq#rs", "zrs"), "expect": False},
    {"name": "trailing backspaces", "args": ("abcd##", "ab"), "expect": True},
    {"name": "about 45,000 keys each, same text", "args": long_pair(16_500, 115, True)},
    {"name": "about 45,000 keys each, first letter differs", "args": long_pair(16_500, 116, False)},
]


def typed(keys):
    text = []
    for ch in keys:
        if ch != "#":
            text.append(ch)
        elif text:
            text.pop()
    return text


def brute(s, t):
    return typed(s) == typed(t)


def random_cases(rng: random.Random):
    for _ in range(150):  # anything goes: mostly different
        s = "".join(rng.choice("ab#") for _ in range(rng.randint(1, 8)))
        t = "".join(rng.choice("ab#") for _ in range(rng.randint(1, 8)))
        yield (s, t)
    for _ in range(150):  # two ways of typing one short text, sometimes changed
        text = "".join(rng.choice("abc") for _ in range(rng.randint(0, 4)))
        other = text
        if text and rng.random() < 0.4:
            k = rng.randrange(len(text))
            other = text[:k] + rng.choice("abcd") + text[k + 1 :]
        s, t = keystrokes(text, rng) or "#", keystrokes(other, rng) or "#"
        yield (s, t)
