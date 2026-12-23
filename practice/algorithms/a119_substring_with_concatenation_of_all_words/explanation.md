## Understand the problem

Write `w` for the word length, `k` for the number of words and `n` for `len(s)`. A match is a
substring of length `k * w`. Cut it every `w` characters and you get `k` pieces; it's a match when
those pieces are exactly the words, counted with repeats.

| `s` | `words` | Answer | Note |
|---|---|---|---|
| `"dogcatcatdog"` | cat, dog | `[0, 6]` | |
| `"abababab"` | ab, ba | `[]` | the right letters, cut in the wrong places |
| `"inkpenpeninkpen"` | pen, ink, pen | `[0, 3, 6]` | a repeated word, overlapping matches |
| `"xdogcat"` | cat, dog | `[1]` | a match can start at any index, not only multiples of `w` |
| `"ab"` | ab, ab | `[]` | `k * w` is longer than `s` |

Edge cases to raise: repeated words (count them, don't use a set), `k * w > n`, matches that start
at an index that isn't a multiple of `w`, and overlapping matches.

## Brute force

For every start from 0 to `n - k * w`, cut the `k` pieces and count them, stopping at the first
piece that isn't needed:

```python
w, k = len(words[0]), len(words)
total = w * k
need = Counter(words)
result = []
for i in range(len(s) - total + 1):
    seen = Counter()
    for j in range(k):
        word = s[i + j * w : i + (j + 1) * w]
        if seen[word] >= need[word]:
            break  # not a word, or one copy too many
        seen[word] += 1
    else:  # no break: all k pieces fitted
        result.append(i)
```

Up to `n` starts, `k` pieces each, and O(w) to cut and hash a piece: **O(n · k · w)**. The early
`break` makes random text fast, but not every text. With `s = "aaa...ab"` (10,000 characters) and
`words` = 4,999 copies of `"a"` plus one `"b"`, each start reads 4,999 `a`s before it fails: 25
million piece checks.

The waste is the same as in every window problem. The pieces of the match at `i + w` are the
pieces at `i`, minus the first, plus one more at the end, and we cut and count them all again.

## The key insight: one sliding window per offset

Starts `i` and `i + w` cut `s` in the same places, so group the starts by `i mod w`. For one offset
`r`, cutting at `r, r + w, r + 2w, ...` turns `s` into a sequence of words, and every candidate
start with remainder `r` is a run of `k` consecutive words in that sequence. With
`s = "dogcatcatdog"` and `w = 3`:

| Offset | Pieces | Runs of 2 that match |
|---|---|---|
| 0 | dog, cat, cat, dog | dog cat (at 0), cat dog (at 6) |
| 1 | ogc, atc, atd | none |
| 2 | gca, tca, tdo | none |

Within one offset this is [Find All Anagrams in a String](#/algo/problem/a124_find_all_anagrams_in_a_string)
with words in place of letters: find every run of `k` pieces whose counts equal the counts of
`words`. A [sliding window](#/algo/learn/patterns/sliding-window) over the pieces does it, with a
[hash map](#/algo/learn/patterns/hashing) counting the words inside. For each new piece on the
right:

- **It isn't a word at all.** No match can contain it. Empty the window and restart just after it.
- **It's one copy too many.** Drop pieces from the left until its count fits again. Every window
  that still contains all those copies is invalid, so no start before the new left edge can match.
- **The window holds `k` words.** No count is above `need`, and the counts add up to `k`, the
  total of `need`, so every count is exactly right. Record the window's start, then drop its first
  piece so the window can move on.

```mermaid
flowchart TD
  A["next piece on the right"] --> B{"in words?"}
  B -- no --> C["empty the window<br/>restart after the piece"]:::warn
  B -- yes --> D["count it"]
  D --> E{"more copies<br/>than words has?"}
  E -- yes --> F["drop the leftmost piece"] --> E
  E -- no --> G{"k pieces<br/>in the window?"}
  G -- yes --> H["record the start<br/>drop the leftmost piece"]:::good
```

All three cases on `s = "catcatdogxyzdogcat"`, `words = ["cat", "dog"]`, offset 0. The pieces start
at characters 0, 3, 6, 9, 12 and 15:

```array
label: pieces
values: cat cat dog xyz dog cat
indices: false
pointers: left=0 right=1
highlight: 0 1
caption: a second cat is one too many: drop the first cat
---
label: pieces
values: cat cat dog xyz dog cat
indices: false
pointers: left=1 right=2
highlight: 1 2
dim: 0
caption: cat, dog: two words, every count right. Record 3, drop the cat
---
label: pieces
values: cat cat dog xyz dog cat
indices: false
pointers: right=3
dim: 0..2
caption: xyz isn't a word: empty the window and restart after it
---
label: pieces
values: cat cat dog xyz dog cat
indices: false
pointers: left=4 right=5
highlight: 4 5
dim: 0..3
caption: dog, cat: record 12
```

Offsets 1 and 2 cut pieces like `"atc"` and `"tca"`, which aren't words, so their windows keep
restarting and record nothing. The answer is `[3, 12]`.

## The solution

```solution
```

**Why it's correct.** Every candidate start belongs to exactly one offset, and its window is a run
of `k` pieces there. For each piece added at the right, the window's left edge is the earliest
start that could still match (the restarts and drops only skip starts whose window contains a
non-word or too many copies of a word), so a matching run is recorded when its last piece arrives.

What to watch for:

- **The pieces must be whole.** `right` steps by `w` and stops at `n - w`, so the last piece is
  never cut short.
- **Reset between offsets.** Each offset starts with an empty window and its own `left`.
- **Recording then dropping.** After a record, the window has `k - 1` words, so the next piece can
  complete the next overlapping match (`[0, 3, 6]` in Example 3).

## Complexity

- **Time: O(n · w + k · w).** Counting `words` costs O(k · w). Then, for each of the `w` offsets,
  about `n / w` pieces enter the window once and leave at most once, and each enter or leave cuts
  and hashes a `w`-letter piece, O(w). That's `w · (n / w) · w = n · w`. The `while` loop can drop
  many pieces at once, but only pieces that entered earlier
  ([amortized analysis](#/algo/learn/complexity/amortized-analysis)). Against the brute force's
  O(n · k · w), this is `k` times less work: 5,000 times for 5,000 words.
- **Space: O(k · w)** for the two count maps, which hold at most `k` distinct words, plus the
  output.

## Pitfalls and variations

- **A set of words.** It forgets repeats: Example 3 needs two `pen`s.
- **Trying only starts that are multiples of `w`.** A match can start anywhere (`"xdogcat"` gives
  `[1]`). That is why there are `w` offsets.
- **Forgetting to restart on a non-word.** Without the reset, the window carries counts across a
  piece that can never be part of a match.
- **Sorted output.** The offsets produce indices out of order (all of offset 0's, then offset 1's).
  Here any order is accepted; if sorted output is required, sort at the end.
- **Cutting pieces in O(1).** Slicing and hashing a piece costs O(w). With a rolling hash
  (Rabin-Karp), each piece's hash comes from prefix hashes in O(1), so the scan drops to O(n)
  plus checks for hash collisions. Mention it as the follow-up.
- **Words of different lengths.** Then the cuts aren't fixed and a window no longer fits; it
  becomes a backtracking or dynamic programming problem, much like Word Break.
- The same window over letters: [Find All Anagrams in a String](#/algo/problem/a124_find_all_anagrams_in_a_string)
  and [Permutation in String](#/algo/problem/a116_permutation_in_string). A window that only has to
  *cover* the letters: [Minimum Window Substring](#/algo/problem/a30_minimum_window_substring).
