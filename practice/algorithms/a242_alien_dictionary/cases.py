"""Tests for Alien Dictionary. Several alphabets can fit one list, so checker.py accepts any
string that orders every letter once and keeps every fact the neighbouring words give, and "" only
when the reference found no alphabet. brute() takes a fact from every pair of words, places the
letters one at a time and confirms its order by sorting the words with it.

The time-limited tests have 5,000 words. Taking facts from every pair of words (naive() below)
is correct, since far pairs only repeat what neighbours imply, but compares 12.5 million pairs;
neighbours alone are 5,000 comparisons."""

import random
import string


def alien_key(rank):
    """Sort key for dictionary order under an alphabet given as {letter: position}. Python
    compares lists the same way: first difference decides, and a prefix comes first."""

    def key(word):
        return [rank[ch] for ch in word]

    return key


def alien_sorted(rng, alphabet, count, max_len):
    """count random words over alphabet (its order is the hidden alphabet), sorted by it."""
    rank = {ch: i for i, ch in enumerate(alphabet)}
    words = [
        "".join(rng.choice(alphabet) for _ in range(rng.randint(1, max_len))) for _ in range(count)
    ]
    return sorted(words, key=alien_key(rank))


def large_sorted(seed, count=5000):
    """count words of 1 to 8 letters, sorted by a shuffled 26-letter alphabet."""
    rng = random.Random(seed)
    alphabet = list(string.ascii_lowercase)
    rng.shuffle(alphabet)
    return alien_sorted(rng, alphabet, count, 8)


def ends_with_prefix(seed, count=5000):
    """A sorted list whose last word is replaced by a proper prefix of the word before it."""
    words = large_sorted(seed, count)
    while len(words[-2]) < 2:
        words.pop(-2)
    words[-1] = words[-2][:-1]
    return words


def closes_a_cycle(seed, count):
    """A sorted list, then one more word whose fact with the last word reverses an earlier fact."""
    rng = random.Random(seed)
    alphabet = rng.sample(string.ascii_lowercase, 10)
    words = alien_sorted(rng, alphabet, count, 5)
    last = words[-1]
    # Same first letter as the last word, then a letter that comes earlier in the alphabet than
    # the last word's second letter (or the first letter itself, if it has one letter): the new
    # fact contradicts the order every earlier pair agrees with.
    words.append(last[0] + alphabet[0] if len(last) > 1 and last[1] != alphabet[0] else alphabet[0])
    return words


SHOWN = [
    {"name": "Example 1", "args": (["mup", "mul", "um", "pl"],), "expect": "mupl"},
    {"name": "Example 2", "args": (["xy", "xz", "zy"],), "expect": "xyz"},
    {"name": "Example 3", "args": (["note", "no"],), "expect": ""},
    {"name": "Example 4", "args": (["ka", "ak", "kk"],), "expect": ""},
]

HIDDEN = [
    {"name": "one word: any order of its letters", "args": (["zebra"],)},
    {"name": "one word, one repeated letter", "args": (["aaaa"],), "expect": "a"},
    {"name": "the same word twice", "args": (["cab", "cab"],)},
    {"name": "letters after the first difference say nothing", "args": (["ab", "ba"],)},
    {"name": "a word before its longer extensions", "args": (["ab", "abc", "abd"],)},
    {
        "name": "a word followed by its own prefix, after valid pairs",
        "args": (["ba", "bc", "abc", "ab"],),
        "expect": "",
    },
    {
        "name": "a cycle of three letters",
        "args": (["xa", "xb", "yb", "yc", "zc", "za"],),
        "expect": "",
    },
    {"name": "a word that comes back later", "args": (["ab", "cd", "ab"],), "expect": ""},
    {
        "name": "one-letter words, all 26 in reverse",
        "args": (list(reversed(string.ascii_lowercase)),),
        "expect": string.ascii_lowercase[::-1],
    },
    {"name": "two groups with no fact between them", "args": (["ba", "bc", "ed", "ef"],)},
    {"name": "letters that only appear late in words", "args": (["zx", "zy", "a"],)},
    {"name": "the same fact many times", "args": ([w + "q" for w in "ppppprrrrr"],)},
    {"name": "300 sorted words", "args": (alien_sorted(random.Random(7), "kqzbwm", 300, 6),)},
    {
        "name": "200 words, the last one closes a cycle",
        "args": (closes_a_cycle(8, 200),),
        "expect": "",
    },
    {"name": "5,000 sorted words", "args": (large_sorted(242),), "limit_ms": 500},
    {
        "name": "5,000 words, the last is a prefix of the one before",
        "args": (ends_with_prefix(243),),
        "expect": "",
        "limit_ms": 500,
    },
]


def brute(words):
    """Obviously correct, if slow: take the fact from every pair of words, near or far, place
    the letters one at a time (each time the smallest letter that no unplaced letter must
    precede), then confirm the order by sorting the words with it."""
    facts = set()
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            for a, b in zip(words[i], words[j], strict=False):
                if a != b:
                    facts.add((a, b))
                    break
    left = {ch for word in words for ch in word}
    order = []
    while left:
        free = [c for c in sorted(left) if not any((p, c) in facts for p in left)]
        if not free:
            return ""  # every letter left waits for another one: a cycle
        order.append(free[0])
        left.remove(free[0])
    rank = {ch: i for i, ch in enumerate(order)}
    return "".join(order) if sorted(words, key=alien_key(rank)) == words else ""


def naive(words):
    """The plausible slow version: a fact from every pair of words, not only neighbours, then
    Kahn's algorithm. Correct, but O(n² · L) for n words of length L."""
    after = {ch: set() for word in words for ch in word}
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            first, second = words[i], words[j]
            for a, b in zip(first, second, strict=False):
                if a != b:
                    after[a].add(b)
                    break
            else:
                if len(first) > len(second):
                    return ""
    missing = dict.fromkeys(after, 0)
    for a in after:
        for b in after[a]:
            missing[b] += 1
    ready = [ch for ch, count in missing.items() if count == 0]
    order = []
    while ready:
        ch = ready.pop()
        order.append(ch)
        for b in after[ch]:
            missing[b] -= 1
            if missing[b] == 0:
                ready.append(b)
    return "".join(order) if len(order) == len(after) else ""


def random_cases(rng: random.Random):
    for _ in range(400):
        alphabet = rng.sample("abcdefgh", rng.randint(1, 6))
        words = alien_sorted(rng, alphabet, rng.randint(1, 8), 4)
        r = rng.random()
        if r < 0.2 and len(words) > 1:  # swap two words: usually a contradiction
            i, j = rng.sample(range(len(words)), 2)
            words[i], words[j] = words[j], words[i]
        elif r < 0.3:  # put a proper prefix of a word right after it
            i = rng.randrange(len(words))
            if len(words[i]) > 1:
                words.insert(i + 1, words[i][: rng.randint(1, len(words[i]) - 1)])
        elif r < 0.4:  # any order at all
            rng.shuffle(words)
        yield (words,)
