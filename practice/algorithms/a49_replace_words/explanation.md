## Understand the problem

Each word is handled on its own: find the roots it **starts** with, take the shortest, and put it
in the word's place. With the roots `under`, `un` and `re`:

| Word | Roots it starts with | Becomes |
|---|---|---|
| `undertake` | `under`, `un` | `un` |
| `rerun` | `re` | `re` |
| `rains` | none | `rains` |

Things to check before coding:

- **Only the beginning counts.** `open` contains the root `pen` (Example 2) and still stays `open`.
- **The word may be a root itself.** It still becomes the shortest root it starts with: with the
  roots `tea` and `team`, `tea` stays and `team` becomes `tea`.
- **The word may be shorter than every root**, and then it stays.
- **The spacing is simple**: single spaces, none at the ends. So `split(" ")` and `" ".join(...)`
  undo each other.

## Brute force: test every root on every word

```python
def shorten(word):
    best = word
    for root in dictionary:
        if word.startswith(root) and len(root) < len(best):
            best = root
    return best
```

With `W` words, `D` roots and roots of up to `L` letters this is **O(W · D · L)**. The larger
hidden tests have 7,000 words and 6,000 roots, which is 42 million calls to `startswith`. Sorting
the roots by length, to stop at the first one that fits, doesn't change that: a word that starts
with no root is still compared with all of them.

The waste is easy to see. If the word begins with `t` and no root does, one look should be enough
to rule out all 6,000.

## A better question: is this prefix a root?

A word of 8 letters has only 8 prefixes, however long the dictionary is. So go through the
word's prefixes, from short to long, and ask whether each is a root. The first yes is the
shortest root. A [hash set](#/algo/learn/data-structures/hash-maps-and-sets) answers the question:

```python
def replaceWords(self, dictionary: list[str], sentence: str) -> str:
    roots = set(dictionary)
    longest = max(len(root) for root in roots)

    def shorten(word):
        for end in range(1, min(len(word), longest) + 1):
            if word[:end] in roots:
                return word[:end]
        return word

    return " ".join(shorten(word) for word in sentence.split(" "))
```

This removes the `D` completely, and it's a good answer. Two weaknesses remain:

- Every prefix is sliced and hashed from its first letter again, so a word costs up to
  1 + 2 + ... + L letter steps: **O(L²)**.
- The set can only say "this prefix is not a root". It can't say "and no root continues it", so
  the loop goes on to the longest length even when the first letter already ruled everything out.

## The key insight: walk the word down a trie

A [trie](#/algo/learn/data-structures/tries) stores the roots letter by letter. Each node stands
for a prefix, roots with a common beginning share nodes, and a flag marks the nodes where a root
ends. Here are `under`, `un` and `re`, with the flagged nodes in green:

```mermaid
flowchart TD
  T(("top")) -->|u| U["u"]
  U -->|n| UN["un"]:::good
  UN -->|d| UND["und"]
  UND -->|e| UNDE["unde"]
  UNDE -->|r| UNDER["under"]:::good
  T -->|r| R["r"]
  R -->|e| RE["re"]:::good
```

To shorten a word, start at the top and follow the word's letters down. The next prefix is one
step away from the last, so nothing is read twice. The walk ends in one of three ways:

| The walk | Means | Result |
|---|---|---|
| reaches a flagged node | the letters so far are a root, the shortest one | the letters so far |
| has no edge for the next letter | no root starts this way | the word unchanged |
| runs out of letters | the word is shorter than the roots below it | the word unchanged |

```array
label: undertake
values: u n d e r t a k e
pointers: i=1
highlight: 0 1
dim: 2..8
caption: u, un: flagged. Stop and return "un"; "under" is never reached
---
label: rains
values: r a i n s
pointers: i=1
highlight: 0
dim: 2..4
caption: r has an edge for e but none for a: no root fits
---
label: r
values: r
pointers: i=0
highlight: 0
caption: the letters run out at r, which has no flag: keep the word
```

Stopping at the **first** flag is what makes the answer the shortest root: the walk meets the
prefixes in order of length.

## The solution

```solution
```

**Why it's correct.** After reading `i + 1` letters without returning, the walk is at the node
for `word[: i + 1]`, and none of the shorter prefixes is a root. If this node is flagged,
`word[: i + 1]` is therefore the shortest root. If a letter has no edge, no root starts with the
prefix up to that letter, so no longer root can fit either.

## Complexity

Let `R` be the total number of letters in the dictionary, `S` the length of the sentence and `L`
the length of the longest root.

- **Time: O(R + S).** Building the trie takes one step per letter of the roots. Shortening takes
  at most one step per letter of a word, and at most `L` steps however long the word is.
- **Space: O(R)** for the trie at worst, less when roots share beginnings, plus the output.

**Trie or set?** By this count the trie wins: O(L) per word against O(L²). In Python, with words
as short as these, the set version is in fact faster, because slicing and hashing run in C while
the trie takes an interpreted step per letter and builds an object per node. Say both. The trie
pays off when the strings are long, when the dictionary is used many times, or when the question
is about prefixes that aren't themselves in the dictionary, as in
[Word Search II](#/algo/problem/a50_word_search_ii).

## Pitfalls and variations

- **Returning the last flag instead of the first** gives the longest root: `undertake` would
  become `under`. That version has its uses too. Longest-prefix matching is how a router picks a
  route for an address.
- **Leaving out the flag**, and treating the end of the path as the end of a root. `un` would
  never be found, because its node has a child.
- **Returning the letters read so far when the walk falls off**: `rains` would become `r`.
- **Using `sentence.replace(root, ...)`**. It also changes the middle of words, as in `open`.
- **Saving nodes.** If the walk that inserts a root meets a flag, the insertion can stop: a
  shorter root will always win. `under` need not be stored once `un` is there. To make it work
  for every order, insert the roots from short to long.
- **Follow-up: how many roots start with a given prefix?** Keep a count on each node of the roots
  that pass through it.
- **Follow-up: the roots change while the program runs.** Inserting is the same O(L) walk.
  Removing clears the flag, and deletes the nodes left without children on the way back up.
- **Follow-up: words with no separators.** Splitting a run of letters into dictionary words is
  [Word Break](#/algo/problem/a19_word_break), where a trie finds every word that starts at a
  given position in one walk.
