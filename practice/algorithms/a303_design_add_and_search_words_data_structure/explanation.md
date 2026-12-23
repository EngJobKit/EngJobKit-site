## Understand the problem

A dot stands for exactly one letter, any letter; every other character must match itself; and the
search must cover the whole word. With the words `rope`, `ripe` and `rip` added:

| Search | Matches | Result |
|---|---|---|
| `rip` | `rip` | `True` |
| `r.pe` | `rope`, `ripe` | `True` |
| `r..` | `rip` | `True` |
| `ro.` | none: `rope` has four letters | `False` |
| `.op` | none | `False` |

Cases to settle before designing anything:

- **Searches before any word is added** return `False`.
- **A dot can't stand for a missing letter.** `ca.` matches neither `ca` nor `cats`.
- **A word that is the beginning of another.** With only `bandage` added, `ba.d` must be `False`.
  It becomes `True` once `band` itself is added.
- **Searches with no dots** are plain lookups, and should cost no more than one.
- **Dots at the front** are the hardest case for most designs: the very first letter is unknown.

## Brute force: compare with every word

Keep the words in a list and compare the search with each:

```python
def search(self, word: str) -> bool:
    return any(
        len(w) == len(word) and all(p in (".", c) for p, c in zip(word, w)) for w in self.words
    )
```

That is **O(n · L)** per search for `n` words of length up to `L`. The usual improvements each
leave something on the table:

| Design | Cost of a search with dots | Catch |
|---|---|---|
| a list, compared word by word | O(n · L) | every search touches every word |
| a set per length, and a regular expression for searches with dots | O(n · L) for the `n` words of that length | many words share a length |
| a set, trying all 26 letters at each dot | O(26^d · L) for `d` dots | 676 lookups for two dots, and 26 times more for each extra dot |

The timed hidden test adds 2,400 five-letter words and then makes 2,400 searches with two dots.
The regular-expression version makes about 6 million `fullmatch` calls there, around half a
second in Python. The trie below needs a few milliseconds, because after the first two letters
hardly any branches are left to try.

## The key insight: a trie in which a dot branches

Store the words in a [trie](#/algo/learn/data-structures/tries), exactly as in
[Implement Trie](#/algo/problem/a302_implement_trie_prefix_tree): one edge per letter, words with
a common beginning sharing nodes, and a flag where a word ends. Here it is after the adds of
Example 1. Green nodes are flagged.

**Step 1.** `addWord("rope")` creates a path of four nodes. `addWord("ripe")` shares the `r`
node and branches off with three new ones:

```mermaid
flowchart LR
  R(("root")) -->|r| N1["r"]
  N1 -->|o| N2["ro"]
  N2 -->|p| N3["rop"]
  N3 -->|e| N4["rope"]:::good
  N1 -->|i| N5["ri"]
  N5 -->|p| N6["rip"]
  N6 -->|e| N7["ripe"]:::good
```

**Step 2.** `addWord("rip")` finds its whole path already there and only sets the flag on `rip`:

```mermaid
flowchart LR
  R(("root")) -->|r| N1["r"]
  N1 -->|o| N2["ro"]
  N2 -->|p| N3["rop"]
  N3 -->|e| N4["rope"]:::good
  N1 -->|i| N5["ri"]
  N5 -->|p| N6["rip"]:::good
  N6 -->|e| N7["ripe"]:::good
```

A search is a walk from the root. A letter allows one edge, so the walk follows it, or fails if
it's missing. A dot allows every edge, so the walk tries the children one at a time, depth-first,
and stops at the first one that leads to a full match. This is
[backtracking](#/algo/learn/patterns/backtracking): go down one branch, and back up to try the
next when it fails.

Here is `search("r.p")`. The `r` node's first child is `o`, so the walk tries that branch first:

| Step | At node | Next character | What happens |
|---|---|---|---|
| 1 | root | `r` | follow the `r` edge |
| 2 | `r` | `.` | a dot: try the children in turn, `o` first |
| 3 | `ro` | `p` | follow the `p` edge |
| 4 | `rop` | end | no word ends here: back up to `r` |
| 5 | `r` | `.` | the next child, `i` |
| 6 | `ri` | `p` | follow the `p` edge |
| 7 | `rip` | end | a word ends here: `True` |

```mermaid
flowchart LR
  R(("root")) -->|r| N1["r"]:::accent
  N1 -->|o| N2["ro"]:::bad
  N2 -->|p| N3["rop"]:::bad
  N3 -->|e| N4["rope"]:::muted
  N1 -->|i| N5["ri"]:::good
  N5 -->|p| N6["rip"]:::good
  N6 -->|e| N7["ripe"]:::muted
```

Red is the branch the dot tried first and abandoned, green the one that matched, and grey nodes
were never visited. Only the dot made a choice: every other step had exactly one edge to follow.

## The solution

```solution
```

**Why it's correct.** `_match(node, word, i)` answers whether some added word, read from `node`
down, spells out `word[i:]`. If `word[i]` is a letter, any such word must go through that one
edge, so following it loses nothing. If it is a dot, the word goes through some child, and trying
every child covers all of them. When the characters run out, the walk has used exactly
`len(word)` edges, so the lengths match, and the flag says whether a word ends there.

What to watch for:

- **Return the flag at the end, not `True`.** Otherwise `ba.d` matches `bandage`, whose path
  passes through `band`.
- **A generator inside `any()`, not a list.** `any(self._match(...) for ...)` stops at the first
  child that matches; `any([...])` explores every child before looking at any answer.
- **Recursion only at dots.** Following letters in a loop keeps the call stack at most three
  frames deep with two dots. A version that recurses on every character is also fine here, at
  most 26 frames.
- **Searches never create nodes.** Use `children.get`, not `setdefault`, in the walk.

## Complexity

With `L` the length of the word:

| Method | Time | Extra space |
|---|---|---|
| `WordDictionary()` | O(1) | O(1) |
| `addWord(word)` | O(L) | up to `L` new nodes |
| `search(word)`, no dots | O(L) | O(1) |
| `search(word)`, `d` dots | O(26^d · L) at worst | O(d) for the recursion |

The worst case for a search is dots at the front, where the nodes are widest: `..` visits up to
26 nodes at depth one and 676 at depth two before the letters take over. With at most two dots
that is a fixed bound, and in practice it is far smaller, because deeper nodes have few children:
a dot in the middle of a word usually has only a handful of edges to try. The trie itself takes
**O(T)** space for `T` letters added in total, less when words share beginnings.

## Pitfalls and variations

- **Treating `.` as "any number of letters"**, as `.*` means in a regular expression. Here it is
  exactly one, which is why the lengths must match.
- **Building a regular expression from user input** works here only because the searches contain
  nothing but letters and dots. In general, escape the input first.
- **Follow-up: a `*` that matches any run of letters, even an empty one.** At a `*`, either skip
  it (stay at the node and move on in the pattern) or let it take one letter (go to any child and
  stay on the `*`). Memoize on `(node, i)` so the same state isn't explored twice.
- **Follow-up: count the matching words** instead of answering yes or no. Add up the counts over
  the children, with no early stop, or keep on each node the number of words below it so that a
  search ending in dots needs no further walk.
- **Follow-up: many dots at the front.** Keep a second trie of the words reversed, and walk
  whichever one lets the search start with more fixed letters. Grouping the words by length also
  helps when a search is nearly all dots.
- **Follow-up: find every word in a grid of letters.** That is
  [Word Search II](#/algo/problem/a50_word_search_ii): the same depth-first walk down a trie,
  steered by the grid instead of by a pattern.
