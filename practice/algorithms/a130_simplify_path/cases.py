"""Tests for Simplify Path. Expected outputs come from solution.py, checked against brute(), the
standard library's posixpath.normpath.

The time-limited tests defeat naive(), which rewrites the string with regular expressions until
nothing changes. A deep path that climbs back up loses only one "name/.." pair per pass: O(n²)."""

import posixpath
import random
import re

SHOWN = [
    {"name": "Example 1", "args": ("/usr//local/./bin/",), "expect": "/usr/local/bin"},
    {
        "name": "Example 2",
        "args": ("/home/ada/docs/../../bob/./notes",),
        "expect": "/home/bob/notes",
    },
    {"name": "Example 3", "args": ("/../tmp/.../x/..",), "expect": "/tmp/..."},
]


def down_and_back(depth: int) -> str:
    """depth directories down, then depth ".." back to the root."""
    return "/d" * depth + "/.." * depth


def noisy_climb(depth: int, stay: int, seed: int) -> str:
    """depth names with "." and empty pieces mixed in, then enough ".." to climb back to the
    first `stay` names, then two more names."""
    rng = random.Random(seed)
    parts = []
    for i in range(depth):
        parts.append(f"n{i % 97}")
        parts += rng.choice([[], [], ["."], [""], [".", ""]])
    parts += [".."] * (depth - stay) + ["top", "...", ""]
    return "/" + "/".join(parts)


PIECES = ["", ".", "..", "a", "b", "...", ".x", "..y", "z_1"]


def random_path(rng: random.Random, pieces: int) -> str:
    """Pieces that test every rule: empty, ".", "..", names, and names made of dots."""
    return "/" + "/".join(rng.choice(PIECES) for _ in range(pieces))


HIDDEN = [
    {"name": "the root", "args": ("/",), "expect": "/"},
    {"name": "only slashes", "args": ("///",), "expect": "/"},
    {"name": "parent of the root", "args": ("/..",), "expect": "/"},
    {"name": "dots and slashes only", "args": ("/./.././",), "expect": "/"},
    {"name": "climbing back to the root", "args": ("/a/b/c/../../..",), "expect": "/"},
    {"name": "three dots is a name", "args": ("/...",), "expect": "/..."},
    {
        "name": "names that start with dots",
        "args": ("/..hidden/.config/./x",),
        "expect": "/..hidden/.config/x",
    },
    {"name": "trailing and doubled slashes", "args": ("/a//b////",), "expect": "/a/b"},
    {"name": "more .. than directories", "args": ("/a/../../b/../../c",), "expect": "/c"},
    {"name": "digits and underscores", "args": ("/_/1/../2_b",), "expect": "/_/2_b"},
    {"name": "leaving a directory called ...", "args": ("/a/.../..",), "expect": "/a"},
    {"name": "a long name", "args": ("/" + "x" * 300 + "/./y",), "expect": "/" + "x" * 300 + "/y"},
    {"name": "a random path of 200 pieces", "args": (random_path(random.Random(130), 200),)},
    {
        "name": "20,000 characters: 4,000 directories down and back",
        "args": (down_and_back(4_000),),
        "expect": "/",
        "limit_ms": 500,
    },
    {
        "name": "3,600 directories with noise, climbing most of the way back",
        "args": (noisy_climb(3_600, 40, 1301),),
        "limit_ms": 500,
    },
]


def brute(path):
    """The standard library does the same normalisation, except that it keeps a leading "//"
    (POSIX leaves its meaning to the system), so the leading slashes are made one first."""
    return posixpath.normpath("/" + path.lstrip("/"))


def naive(path):
    """Rewrite the string until nothing changes: squeeze slashes, drop "/." pieces, remove
    "/name/.." pairs and ".." at the root. Each pass is a fast regex, but a deep path that
    climbs back loses only its innermost pair per pass."""
    previous = None
    while path != previous:
        previous = path
        path = re.sub(r"/+", "/", path)
        path = re.sub(r"/\.(?=/|$)", "", path)
        path = re.sub(r"/(?!\.\.(?:/|$))[^/]+/\.\.(?=/|$)", "", path)
        path = re.sub(r"^(?:/\.\.)+(?=/|$)", "", path)
    return path.rstrip("/") or "/"


def random_cases(rng: random.Random):
    for _ in range(400):
        yield (random_path(rng, rng.randint(1, 10)),)
