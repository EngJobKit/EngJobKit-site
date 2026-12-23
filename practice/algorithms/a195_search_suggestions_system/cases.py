"""Tests for Search Suggestions System. Expected outputs come from solution.py, checked against
brute(), which scans every product for every prefix of searchWord.

brute() is also the slow approach the time-limited test must reject: 10,000 products and a
1,000-letter search word make it test 10 million prefixes (about 0.6 s), while sorting once and
binary searching each prefix takes about 2 ms, and a trie about 10 ms. The input is already about
90 KB of JSON, so the limit is 250 ms rather than 500. The search word's letters after the first
few match nothing, so the answer stays small."""

import random
import string


def random_products(rng, n, low, high, alphabet=string.ascii_lowercase):
    """n distinct random words with lengths from low to high."""
    seen = set()
    while len(seen) < n:
        seen.add("".join(rng.choice(alphabet) for _ in range(rng.randint(low, high))))
    out = sorted(seen)
    rng.shuffle(out)
    return out


def big_case(seed):
    """10,000 short products; the search word starts like one of them, then 993 more letters."""
    rng = random.Random(seed)
    products = random_products(rng, 10_000, 3, 7)
    seven = [p for p in products if len(p) == 7]
    word = rng.choice(seven) + "".join(rng.choice("xyz") for _ in range(993))
    return products, word


def long_prefixes(seed):
    """300 long products, a third of which share a 60-letter stem with the search word, so the
    suggestions stay non-empty for 60 or more letters."""
    rng = random.Random(seed)
    stem = "".join(rng.choice("ab") for _ in range(60))
    products = set()
    while len(products) < 100:
        products.add(stem + "".join(rng.choice("ab") for _ in range(rng.randint(0, 40))))
    while len(products) < 300:
        products.add("".join(rng.choice("abc") for _ in range(rng.randint(1, 100))))
    products = sorted(products)
    rng.shuffle(products)
    word = stem + "ab" * 50
    return products, word


SHOWN = [
    {
        "name": "Example 1",
        "args": (["carpet", "cart", "car", "camera", "crate"], "cart"),
        "expect": [
            ["camera", "car", "carpet"],
            ["camera", "car", "carpet"],
            ["car", "carpet", "cart"],
            ["cart"],
        ],
    },
    {
        "name": "Example 2",
        "args": (["tree", "trie", "try"], "tea"),
        "expect": [["tree", "trie", "try"], [], []],
    },
    {
        "name": "Example 3",
        "args": (["apricot", "banana", "apple", "app"], "app"),
        "expect": [["app", "apple", "apricot"], ["app", "apple", "apricot"], ["app", "apple"]],
    },
]

HIDDEN = [
    {"name": "one product, every prefix matches", "args": (["k"], "k"), "expect": [["k"]]},
    {
        "name": "no product starts with the first letter",
        "args": (["dog", "cat"], "bird"),
        "expect": [[], [], [], []],
    },
    {
        "name": "the search word is longer than every product",
        "args": (["ox", "owl"], "owlet"),
        "expect": [["owl", "ox"], ["owl"], ["owl"], [], []],
    },
    {
        "name": "alphabetical order, not shortest first",
        "args": (["mzz", "maaaa", "mb", "mab", "m"], "m"),
        "expect": [["m", "maaaa", "mab"]],
    },
    {
        "name": "more than three match: the three smallest",
        "args": (["sea", "seal", "seam", "set", "sew"], "seal"),
        "expect": [
            ["sea", "seal", "seam"],
            ["sea", "seal", "seam"],
            ["sea", "seal", "seam"],
            ["seal"],
        ],
    },
    {
        "name": "products in reverse order",
        "args": (["zebra", "yak", "wolf", "wasp", "walrus", "vole"], "wa"),
        "expect": [["walrus", "wasp", "wolf"], ["walrus", "wasp"]],
    },
    {
        "name": "every product is a prefix of the next",
        "args": (["aaaa", "a", "aaaaa", "aa", "aaa"], "aaaaaa"),
    },
    {
        "name": "a one-letter search word",
        "args": (["queue", "quiz", "quay", "quote", "quack"], "q"),
    },
    {
        "name": "matches the last product in sorted order",
        "args": (["apple", "kiwi", "zucchini"], "zu"),
    },
    {"name": "300 long products sharing a long stem", "args": long_prefixes(195)},
    {
        "name": "10,000 products, a 1,000-letter search word",
        "args": big_case(1950),
        "limit_ms": 250,
    },
]


def brute(products, searchWord):
    """For every prefix, scan every product: keep the ones that start with it, and take the
    three smallest."""
    ordered = sorted(products)
    return [
        [p for p in ordered if p.startswith(searchWord[:i])][:3]
        for i in range(1, len(searchWord) + 1)
    ]


def random_cases(rng: random.Random):
    for _ in range(200):
        products = random_products(rng, rng.randint(1, 12), 1, 5, "abc")
        if rng.random() < 0.5:
            word = rng.choice(products) + "".join(
                rng.choice("abc") for _ in range(rng.randint(0, 3))
            )
        else:
            word = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 6)))
        yield (products, word)
