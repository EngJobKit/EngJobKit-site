## Understand the problem

The class stores a set of words and answers two different questions about a string. The
difference between them is the whole problem:

| After `insert("card")` and `insert("cart")` | `search` | `startsWith` |
|---|---|---|
| `"car"` | `False`: only the beginning of words | `True` |
| `"card"` | `True` | `True`: a word starts with itself |
| `"cards"` | `False` | `False`: longer than every word |
| `"cot"` | `False` | `False` |

Cases to settle before designing anything:

- **Questions before any insert.** Both answers are `False`.
- **The same word inserted twice.** It is a set, so the second insert changes nothing.
- **A word that is the beginning of another**, inserted before or after it: `in` and `inn`,
  `band` and `bandage`. Each must be found as a word only once it has been inserted itself.
- **A prefix longer than every word**, such as `cards` above.
- **Long words.** A word can have 2,000 letters, so anything that copies or slices it per letter
  gets expensive.

## The simple design: a set of words

A [hash set](#/algo/learn/data-structures/hash-maps-and-sets) handles two of the three calls:

```python
class Trie:
    def __init__(self) -> None:
        self.words: set[str] = set()

    def insert(self, word: str) -> None:
        self.words.add(word)

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        return any(word.startswith(prefix) for word in self.words)  # every word
```

`insert` and `search` hash the word, which is O(L) for a word of length `L`. `startsWith` is the
problem: a set can only answer "is this exact string here?", so the prefix is compared with every
word, **O(n · P)** for `n` words and a prefix of length `P`. With 15,000 words and 15,000 calls
that is 225 million comparisons.

The tests here can't catch this design by its time. In Python the scan runs at C speed, about
30 ns a word, so the largest input that fits in a test (1,500 words and then 1,500 prefix
questions) takes it under a tenth of a second, too close to the trie for a time limit to separate them
safely. The interviewer will still catch it: the point of the question is a `startsWith` whose
cost doesn't grow with the number of words.

Two repairs come up, and both have a catch:

- **Store every prefix in a second set.** `startsWith` becomes one lookup, but `insert` slices and
  hashes all `L` prefixes of the word: O(L²) time and memory. A 2,000-letter word adds 2,000
  strings holding about 2 million letters.
- **Keep the words sorted** and binary-search for the first word that is not smaller than the
  prefix; the prefix matches if that word starts with it. That is O(P log n) per question, but
  every insert into a sorted list shifts the elements after it, O(n). It is worth mentioning, but
  the trie is what this question asks for.

## The key insight: share the beginnings

Most words can be ruled out at their first letter, yet the set version compares the prefix with
each of them separately. A [trie](#/algo/learn/data-structures/tries) stores the words letter by
letter in a tree instead. Each edge is one letter, so each node stands for the prefix spelled on
the way down to it, and words with a common beginning share those nodes. A flag on a node marks
that a whole word ends there.

Here is the trie growing over three calls. Green nodes have the flag set; blue ones were just
created.

**Step 1.** `insert("card")` starts at the root, finds no edge for `c`, and creates a node for
every letter. Only the last one is flagged:

```mermaid
flowchart LR
  R(("root")) -->|c| C["c"]:::accent
  C -->|a| CA["ca"]:::accent
  CA -->|r| CAR["car"]:::accent
  CAR -->|d| CARD["card"]:::good
```

**Step 2.** `insert("car")` walks down the existing path and creates nothing. It only sets the
flag on the `car` node, which until now was a prefix and not a word:

```mermaid
flowchart LR
  R(("root")) -->|c| C["c"]
  C -->|a| CA["ca"]
  CA -->|r| CAR["car"]:::good
  CAR -->|d| CARD["card"]:::good
```

**Step 3.** `insert("cat")` reuses `c` and `ca`, then branches off with one new node:

```mermaid
flowchart LR
  R(("root")) -->|c| C["c"]
  C -->|a| CA["ca"]
  CA -->|r| CAR["car"]:::good
  CAR -->|d| CARD["card"]:::good
  CA -->|t| CAT["cat"]:::good
```

Both questions are now the same walk from the root, one letter per step, and the walk ends in one
of three ways:

| The walk | `search` | `startsWith` |
|---|---|---|
| reaches the last letter at a flagged node | `True` | `True` |
| reaches the last letter at a node without the flag | `False` | `True` |
| finds no edge for some letter | `False` | `False` |

```array
label: cart
values: c a r t
pointers: i=3
highlight: 0 1 2
caption: c, a, r all have edges; the car node has none for t: False
---
label: ca
values: c a
pointers: i=1
highlight: 0 1
caption: the walk ends at ca: startsWith is True, but search is False (no flag)
---
label: car
values: c a r
pointers: i=2
highlight: 0 1 2
caption: the walk ends at car, which is flagged: both are True
```

The number of words never enters into it: three letters means three steps, whether the trie holds
three words or three million.

## The solution

```solution
```

**Why it's correct.** Two facts hold after every call: there is a node for a string `s` exactly
when some inserted word starts with `s`, and that node's flag is set exactly when `s` itself was
inserted. `insert` keeps both true, since it creates nodes only along the word's own path and
flags the node where the word ends. `startsWith` and `search` then read the two facts directly.

What to watch for:

- **One walk, written once.** `_walk` serves both questions, which differ only in whether they
  check the flag.
- **Questions must not create nodes.** A walk written with `setdefault` or a `defaultdict` adds a
  node for every letter it asks about, and then `startsWith` answers `True` for a prefix that was
  only ever asked about.
- **`children.get(letter)`** returns `None` for a missing edge, so each step is a single
  dictionary lookup.
- **A dict or an array of 26?** The Java and C++ solutions use an array indexed by
  `letter - 'a'`, which is faster but spends 26 slots on every node, even a leaf. A dict stores
  only the edges that exist and works for any alphabet.

## Complexity

With `L` the length of the word and `P` the length of the prefix:

| Method | Time | Extra space |
|---|---|---|
| `Trie()` | O(1) | O(1) |
| `insert(word)` | O(L) | up to `L` new nodes |
| `search(word)` | O(L) | O(1) |
| `startsWith(prefix)` | O(P) | O(1) |

No call depends on the number of words stored. The whole trie takes **O(T)** space for `T` letters
inserted in total, and less when words share beginnings, since a shared prefix is stored once.

The constant matters, though: in Python each node costs a few hundred bytes (an object plus a
dict), and an array of 26 children costs over 100 bytes per node in Java or C++. A trie of a
million letters can take hundreds of megabytes, which is worth saying when the interviewer asks
about scale.

## Pitfalls and variations

- **No flag**, treating every node as a word: `search("car")` returns `True` after
  `insert("card")`. The opposite slip, setting the flag on every node of the path, has the same
  effect.
- **A mutable default argument**, as in `def __init__(self, children={})`. Python evaluates the
  default once, so every node shares one dict and the tree collapses into a single node.
- **Counting instead of flagging.** A flag makes a repeated insert harmless. If you keep a count
  of words per node (see below), check whether the word is new before adding to the counts.
- **Follow-up: how many words start with a prefix?** Store a counter on each node and add one to
  every node along the path when a new word is inserted. The answer is the counter at the
  prefix's node.
- **Follow-up: delete a word.** Clear its flag, then remove the nodes left with no children and
  no flag on the way back up, so `startsWith` stops matching the deleted word.
- **Follow-up: autocomplete.** Walk to the prefix's node, then search its subtree for words
  (depth-first gives them in alphabetical order if children are visited from `a` to `z`), or keep
  the best few suggestions on each node so a lookup is just the walk.
- **Follow-up: a wildcard letter.** `search("c.t")`, where `.` matches any letter, is
  [Design Add and Search Words](#/algo/problem/a303_design_add_and_search_words_data_structure):
  the walk branches at every dot.
- **Follow-up: save memory.** A radix tree (compressed trie) merges each chain of nodes with one
  child into a single edge labelled with a string.

Tries come back in [Replace Words](#/algo/problem/a49_replace_words), which walks a word down the
trie to find its shortest root, and in [Word Search II](#/algo/problem/a50_word_search_ii), which
abandons a path through the grid as soon as it isn't the prefix of any word.
