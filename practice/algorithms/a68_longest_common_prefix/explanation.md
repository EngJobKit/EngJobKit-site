## Understand the problem

We want the longest string that all of `strs` start with. It is a prefix of `strs[0]` (and of
every other string), so the answer is `strs[0][:k]` for the largest `k` that works.

| `strs` | Answer | Why |
|---|---|---|
| `["interview", "internet", "interval"]` | `"inter"` | they first differ at index 5 |
| `["stack", "queue", "heap"]` | `""` | the first characters differ |
| `["prefix", "pre", "prefixes"]` | `"pre"` | the shortest string is the whole prefix |
| `["solo"]` | `"solo"` | one string is its own longest common prefix |
| `["abc", ""]` | `""` | the empty string has only the empty prefix |
| `["same", "same"]` | `"same"` | identical strings |

The two ways the prefix can end: the strings **disagree** at some position, or the shortest
string **runs out**. Code that handles only the first case reads past the end of a short string.
[Clarify](#/algo/learn/approach/clarify-and-work-examples) the empty cases: here the list always
has at least one string, but a string can be empty.

## Brute force: try every candidate prefix

Try the prefixes of `strs[0]` from the longest down, and return the first that every string starts
with:

```python
def longestCommonPrefix(self, strs: list[str]) -> str:
    first = strs[0]
    for k in range(len(first), -1, -1):
        if all(word.startswith(first[:k]) for word in strs):
            return first[:k]
```

With n strings of length m, there are m + 1 candidates, and checking one costs up to n·k
character comparisons: **O(n·m²)** at worst, when the answer is short and the strings are long
and similar. It also redoes work: checking `"interv"` compares the same five characters that
checking `"inter"` will compare again.

A better-known version scans horizontally: start with `prefix = strs[0]` and shorten it against
each string in turn (`while not word.startswith(prefix): prefix = prefix[:-1]`). It's simpler, but
each failed `startswith` rescans the prefix.

## The key insight: compare column by column

Line the strings up and read down the columns. Column `j` is part of the answer exactly when every
string has a character at `j` and they're all equal. The first column that fails ends the prefix,
and nothing after it matters.

On `["flask", "flame", "flat", "fl"]`:

```grid
collabels: 0 1 2 3 4
f l a s k
f l a m e
f l a t _
f l _ _ _
highlight: 0,0 1,0 2,0 3,0
caption: column 0: every string has an f
---
collabels: 0 1 2 3 4
f l a s k
f l a m e
f l a t _
f l _ _ _
highlight: 0,1 1,1 2,1 3,1
dim: 0,0 1,0 2,0 3,0
caption: column 1: every string has an l
---
collabels: 0 1 2 3 4
f l a s k
f l a m e
f l a t _
f l _ _ _
highlight: 3,2
dim: 0,0 1,0 2,0 3,0 0,1 1,1 2,1 3,1
caption: column 2: "fl" has run out. The answer is "fl"
```

Each column is checked once, top to bottom, and the scan stops at the first failure. So the work
is at most n comparisons for each column of the answer, plus one failing column: no character is
compared twice.

```mermaid
flowchart LR
  A["j = 0"] --> B{"every word has<br/>index j, equal to strs[0][j]?"}
  B -- yes --> C["j += 1"] --> B
  B -- no --> D["return strs[0][:j]"]:::good
```

## The solution

```solution
```

Reading `strs[0]` character by character also handles the case where `strs[0]` is the shortest
string: the loop simply ends, and all of `strs[0]` is returned. The check `j == len(word)` comes
before `word[j]`, so a shorter string never reads past its end.

## Complexity

- **Time: O(n·(p + 1))**, where p is the length of the answer: n comparisons per matched column,
  plus one column that fails. That is at most O(S), the total number of characters, since no
  character is read twice.
- **Space: O(1)** besides the answer, which is one slice at the end.

Every reasonable approach here is O(S) or close to it, and the input is at most 200 strings of 200
characters, so the tests check correctness only. The interviewer is listening for the two stopping
conditions and the column-by-column scan.

## Pitfalls and variations

- **Forgetting that a string can run out** (`["ab", "a"]`): `word[j]` raises an `IndexError`, or
  reads garbage in C++.
- **Building the prefix with `+=`** one character at a time copies it every step; slice once at the
  end.
- **Sorting first.** After sorting, the common prefix of all the strings is the common prefix of the
  first and last (they are the most different). Correct, but sorting costs O(S log n). Python's
  `min(strs)` and `max(strs)` find those two strings in O(S) without sorting.
- **Binary search on the length** also works: "do all strings share the first k characters?" is
  true for small k and false after some point. It costs O(S log m) and is only worth mentioning.
- **Many queries over the same strings** (a follow-up): put the strings in a
  [trie](#/algo/learn/data-structures/tries). The common prefix is the path from the root while
  each node has exactly one child and isn't the end of a word.
- Related: [Group Anagrams](#/algo/problem/a29_group_anagrams) and
  [Replace Words](#/algo/problem/a49_replace_words), which also compare many strings at once.
