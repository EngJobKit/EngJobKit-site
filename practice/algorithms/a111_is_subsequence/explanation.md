## Understand the problem

We need to find the characters of `s` inside `t`, **in order**, with any gaps between them.
Order is the whole difficulty: having the right letters isn't enough.

| `s` | `t` | Answer | Why |
|---|---|---|---|
| `"dot"` | `"dragonfruit"` | True | d, o, t appear in that order |
| `"fog"` | `"dragonfruit"` | False | the o and the g come before the f |
| `"aa"` | `"banana"` | True | two different a's |
| `"aab"` | `"ab"` | False | `t` has only one a to give |
| `""` | anything | True | delete everything |
| `"a"` | `""` | False | nothing to match with |

Edge cases to mention: an empty `s` (always True), an empty `t` (True only if `s` is empty too),
and `s` longer than `t` (always False, though the main loop handles it anyway).

## Brute force

Generating every subsequence of `t` and looking for `s` among them is 2^len(t) work: hopeless.

A sensible slow answer treats it as a
[two-sequence DP](#/algo/learn/dynamic-programming/two-sequences-and-grids): `can[i][j]` is True
when the first `i` characters of `s` are a subsequence of the first `j` characters of `t`. Either
`t[j - 1]` isn't used, or it matches `s[i - 1]` and the shorter prefixes worked:

```python
can = [[i == 0 for _ in range(len(t) + 1)] for i in range(len(s) + 1)]
for i in range(1, len(s) + 1):
    for j in range(1, len(t) + 1):
        can[i][j] = can[i][j - 1] or (s[i - 1] == t[j - 1] and can[i - 1][j - 1])
return can[len(s)][len(t)]
```

It's correct, but **O(len(s) × len(t))** time and space: 10^8 cells here. (It's also what you get
from "is the longest common subsequence as long as `s`?") The table keeps track of every way to
match, and we'll see that only one way matters.

## The key insight: match each character as early as possible

Walk through `t` once, with a pointer `i` at the next character of `s` still to be found. When
`t[j] == s[i]`, use that copy and move `i` on. If `i` reaches the end of `s`, everything matched.

Why taking the **first** match is always safe: suppose some way of matching uses a later copy of
`s[i]`. Swap in the earlier copy instead. The rest of the match still works, because everything it
used comes after the later copy, so it comes after the earlier one too. An earlier match never
leaves less room for the rest of `s`. That's a [greedy](#/algo/learn/patterns/greedy) choice with
a one-line exchange argument.

So the walk needs no table and never backs up. It's the
[two pointers](#/algo/learn/patterns/two-pointers) "one per sequence" shape: `j` moves every
step, `i` only on a match. Example 1, `s = "dot"`:

```array
label: t
values: d r a g o n f r u i t
pointers: j=0
highlight: 0
caption: looking for "d": it matches t[0], so i moves on to "o"
---
label: t
values: d r a g o n f r u i t
pointers: j=4
highlight: 0 4
dim: 1 2 3
caption: r, a and g aren't "o" and are skipped. t[4] matches: now look for "t"
---
label: t
values: d r a g o n f r u i t
pointers: j=10
highlight: 0 4 10
dim: 1 2 3 5 6 7 8 9
caption: t[10] matches the last character: i reaches len(s), True
```

And Example 2, `s = "fog"`: the walk skips `d r a g o n` looking for `f`, matches `f` at index 6,
then looks for `o` in `r u i t`, runs out of `t`, and returns False.

## The solution

```solution
```

The loop stops as soon as `i` reaches the end of `s`, so a match early in a long `t` returns
quickly, and an empty `s` returns True without reading `t`. If `t` runs out first, `i` is short of
`len(s)`.

## Complexity

- **Time: O(len(t)).** `j` visits each character of `t` at most once, and each step is O(1).
- **Space: O(1).** Two indices.

The DP needed O(len(s) × len(t)) for both.

## The follow-up: many strings `s` against the same `t`

Walking `t` again for every `s` costs O(len(t)) per query. If `t` is long and there are millions
of queries, preprocess `t` once: for each letter, the sorted list of positions where it appears.
Then each character of `s` is one [binary search](#/algo/learn/patterns/binary-search) for its
first position after the previous match:

```python
from bisect import bisect_right
from collections import defaultdict


def build_index(t: str) -> dict[str, list[int]]:
    positions = defaultdict(list)
    for j, ch in enumerate(t):
        positions[ch].append(j)  # appended in order, so each list is sorted
    return positions


def is_subsequence(s: str, positions: dict[str, list[int]]) -> bool:
    last = -1  # position in t of the previous match
    for ch in s:
        spots = positions.get(ch, [])
        k = bisect_right(spots, last)  # the first occurrence after `last`
        if k == len(spots):
            return False
        last = spots[k]
    return True
```

That's O(len(t)) once, then **O(len(s) log len(t))** per query. A table `next[j][c]`, the first
position at or after `j` holding letter `c`, makes each step O(1) at the cost of 26 × len(t)
memory.

## Pitfalls and variations

- **Checking letters but not order.** Counting letters, or `all(c in t for c in s)`, accepts
  `"fog"` in `"dragonfruit"`.
- **Searching from the start of `t` for every character.** `t.find(c)` without a start position
  can match the same character twice or go backwards. Search from just after the previous match:
  `t.find(c, last + 1)`.
- **Forgetting the empty cases.** Indexing `s[i]` when `s` is empty fails unless the loop checks
  `i < len(s)` first.
- **A Python idiom worth knowing.** `it = iter(t)` and then `all(c in it for c in s)` is the same
  greedy walk: each `in` consumes the iterator up to the match.
- **Count how often `s` appears in `t` as a subsequence** (Distinct Subsequences). Now every way of
  matching counts, so the greedy shortcut is gone and the DP table comes back.
- **The longest common subsequence of two strings** is the general problem, and it needs the
  table: [Longest Common Subsequence](#/algo/problem/a09_longest_common_subsequence).
- **Which of many words are subsequences of `t`?** Bucket the words by the letter each is waiting
  for, then walk `t` once and advance every word waiting on each letter. That's O(len(t) + total
  length of the words).
