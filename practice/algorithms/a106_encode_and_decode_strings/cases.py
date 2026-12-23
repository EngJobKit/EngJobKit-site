"""Tests for Encode and Decode Strings. The tests call roundTrip(strs), which must return
decode(encode(strs)), and expect the original list back.

No test has a time limit: every sensible encoding is O(total length), and these inputs are small.
The hidden tests are built to break encodings that aren't reversible: strings containing every
delimiter someone might pick (",", "|", ";", "#", ":", spaces, newlines, tabs, NUL and other
control characters, characters 255 to 257), strings that look like length headers, backslashes
for escape schemes that forget to escape the escape character, empty strings anywhere, an empty
list and a list of one empty string."""

import random

SHOWN = [
    {"name": "Example 1", "args": (["hello", "world"],), "expect": ["hello", "world"]},
    {"name": "Example 2", "args": (["4#ab", "", "#", "12"],), "expect": ["4#ab", "", "#", "12"]},
    {"name": "Example 3", "args": ([],), "expect": []},
    {"name": "Example 4", "args": ([""],), "expect": [""]},
]

EVERY_DELIMITER = ["a,b", "c|d", "e;f", "g#h", "i:j", "k l", "m\nn", "o\tp", "q\x00r", "s/t",
                   "u\\v", 'w"x', "y'z", "\r\n", "\x1e\x1f"]  # fmt: skip

# Characters people pick as "a delimiter that never appears", plus ones that need care.
NASTY = "#,|;: \n\t\r\x00\x01\x1e\x1f\\\"'/0123456789aZ\xff\u0100\u0101é日😀"


def random_strings(seed: int, count: int) -> list[str]:
    """count strings of length 0 to 120 drawn from NASTY: lengths of one, two and three digits."""
    rng = random.Random(seed)
    return ["".join(rng.choice(NASTY) for _ in range(rng.randint(0, 120))) for _ in range(count)]


HIDDEN = [
    {"name": "only empty strings", "args": (["", "", ""],)},
    {"name": "empty strings at both ends", "args": (["", "middle", ""],)},
    {"name": "empty strings at the end", "args": (["a", "", ""],)},
    {"name": "every common delimiter inside the strings", "args": (EVERY_DELIMITER,)},
    {"name": "every character from 0 to 255", "args": (["".join(map(chr, range(256)))],)},
    {"name": "strings that look like lengths", "args": (["3#abc", "0#", "12#", "#3", "10#x"],)},
    {"name": "only digits", "args": (["1", "22", "333", "0", "00", "4444"],)},
    {"name": "backslashes", "args": (["\\", "\\\\", "\\#", "#\\", "end\\", "\\n"],)},
    {"name": "doubled delimiters", "args": (["##", "#", "# #", " # ", "#0#"],)},
    {
        "name": "beyond 255 and beyond English",
        "args": (["café", "\u0100\u0101", "ÿ", "日本語", "😀"],),
    },
    {"name": "an encoding inside a string", "args": (["2#ab2#cd", "5#hello", "0#0#"],)},
    {
        "name": "lengths 9, 10, 99, 100 and 200",
        "args": (["x" * 9, "#" * 10, "9" * 99, "y" * 100, "#1" * 100],),
    },
    {"name": "one long string", "args": (["0123456789#" * 18 + "01"],)},
    {"name": "200 random strings", "args": (random_strings(106, 200),)},
    {"name": "a single NUL character", "args": (["\x00"],)},
]


def brute(strs):
    """The round trip gives back the original list."""
    return list(strs)


def random_cases(rng: random.Random):
    small = "#,|1\\ \n\x00é"
    for _ in range(300):
        yield (
            [
                "".join(rng.choice(small) for _ in range(rng.randint(0, 6)))
                for _ in range(rng.randint(0, 6))
            ],
        )
