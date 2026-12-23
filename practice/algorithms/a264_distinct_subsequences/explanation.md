## Understand the problem

We count the sets of positions in `s` whose letters, read left to right, spell `t`. Two sets that
spell the same word at different positions are different ways.

| `s` | `t` | Answer | Why |
|---|---|---|---|
| `"banana"` | `"ban"` | 3 | `a`, `n` at positions 1 and 2, 1 and 4, or 3 and 4 |
| `"aaaa"` | `"aa"` | 6 | any 2 of the 4 positions |
| `"abc"` | `"abcd"` | 0 | `t` is longer than `s` |
| `"dog"` | `"god"` | 0 | the letters are there, in the wrong order |
| `"abc"` | `"abc"` | 1 | all positions |
| `"rraabbiitt"` | `"rabit"` | 32 | two choices for each of the 5 letters |

The answer grows fast. Choosing 16 positions out of 33 identical letters already gives
1,166,803,110 ways, and the problem promises only that the final answer fits in 32 bits.

## Brute force: try every set of positions

Choosing `len(t)` positions out of `len(s)` and checking each set is
`C(len(s), len(t))` sets: hopeless beyond tiny inputs. A recursion over both strings is the
better start. Keep a pointer `i` into `s` and `j` into `t`. The letter `s[i]` can always be
skipped, and if it equals `t[j]` it can also be used. The two choices lead to different sets of
positions, so their counts add up:

```python
def count(i: int, j: int) -> int:  # ways to spell t[j:] with letters of s[i:]
    if j == len(t):
        return 1  # all of t is spelt: one complete way
    if i == len(s):
        return 0  # s ran out first
    ways = count(i + 1, j)  # skip s[i]
    if s[i] == t[j]:
        ways += count(i + 1, j + 1)  # use s[i] as t[j]
    return ways


answer = count(0, 0)
```

This is a "count" recursion: every complete way is a separate leaf returning 1, so the number of
calls is at least the answer, up to two billion here, plus every dead end. And the same states
repeat. For `s = "aab"`, `t = "ab"`, the state `count(2, 1)` ("spell `b` from `b`") is reached
both by using the first `a` and by using the second:

```mermaid
flowchart TD
  A["count(0, 0)"] -->|"use a"| B["count(1, 1)"]
  A -->|"skip a"| C["count(1, 0)"]
  B -->|"skip a"| D["count(2, 1)"]
  C -->|"use a"| E["count(2, 1)"]
  C -->|"skip a"| F["count(2, 0) = 0"]
  D -->|"use b"| G["count(3, 2) = 1"]
  E -->|"use b"| H["count(3, 2) = 1"]
  class E,H warn
```

## The key insight: the state is (i, j)

What's left to do depends only on where we are in each string, not on which positions were
chosen so far. So the memo key is the pair `(i, j)`
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)), and there are
`(len(s) + 1) × (len(t) + 1)` of them, at most about a million. Each does O(1) work:
**O(len(s) × len(t))**.

```python
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        return self.count(s, t, 0, 0, {})

    def count(self, s: str, t: str, i: int, j: int, memo: dict) -> int:
        if j == len(t):
            return 1
        if len(s) - i < len(t) - j:
            return 0  # not enough letters left in s: also covers i == len(s)
        if (i, j) not in memo:
            ways = self.count(s, t, i + 1, j, memo)
            if s[i] == t[j]:
                ways += self.count(s, t, i + 1, j + 1, memo)
            memo[(i, j)] = ways
        return memo[(i, j)]
```

The check `len(s) - i < len(t) - j` prunes states that can't finish, which also skips most of
the table when the strings have similar lengths. The recursion goes at most `len(s)` = 1,000 calls
deep.

## Bottom-up: a table over prefixes

The same recurrence works on prefixes, which is the usual form for a table
([two sequences and grids](#/algo/learn/dynamic-programming/two-sequences-and-grids)).
`dp[i][j]` is the number of ways to spell `t[:j]` with letters of `s[:i]`. The last letter of
`s[:i]` is either skipped (`dp[i - 1][j]`, the cell above) or, if it equals `t[j - 1]`, used as
the last letter of `t[:j]` (`dp[i - 1][j - 1]`, the cell diagonally up and left). The empty `t`
has one way in every row: pick nothing. For Example 1, rows follow `s = "banana"` and columns
follow `t = "ban"`:

```grid
collabels: ∅ b a n
rowlabels: ∅ b a n a n a
1 0 0 0
1 1 0 0
1 1 1 0
1 1 1 1
_ _ _ _
_ _ _ _
_ _ _ _
caption: the first column is all 1s; "ban" is spelt once from "ban"
---
collabels: ∅ b a n
rowlabels: ∅ b a n a n a
1 0 0 0
1 1 0 0
1 1 1 0
1 1 1 1
1 1 2 1
_ _ _ _
_ _ _ _
highlight: 3,2 3,1 4,2
caption: the second a: skip it (1 way to spell "ba") or use it after "b" (1): 2
---
collabels: ∅ b a n
rowlabels: ∅ b a n a n a
1 0 0 0
1 1 0 0
1 1 1 0
1 1 1 1
1 1 2 1
1 1 2 3
1 1 3 3
highlight: 4,3 4,2 5,3
caption: the second n: 1 way without it + 2 ways to spell "ba" before it = 3
```

Every row reads only the row above, so one array is enough, as long as each row is computed
from right to left. Going **down** through `j`, `ways[j - 1]` still holds the previous row's
value when `ways[j]` reads it. Going up would let the same letter of `s` be used for two letters
of `t`: with `s = "a"` and `t = "aa"` it would count 1 way instead of 0.

```array
label: ways
values: 1 1 1 1
caption: after "ban": ways to spell "", "b", "ba", "ban"
---
label: ways
values: 1 1 2 1
pointers: j=2
highlight: 1 2
caption: letter a: only t[1] is "a", so ways[2] += ways[1]
```

## The solution

```solution
```

Why it's correct: the ways to spell `t[:j]` from `s[:i]` split into those that don't use
`s[i - 1]` and those that use it as the last letter, `t[j - 1]`. The two groups don't overlap
and together cover every way, so adding their counts counts each way exactly once.

## The overflow trap

The statement promises the *answer* fits in 32 bits, not the counts along the way. Take
`s` = 25 `a`s, a `b`, then 974 more `a`s, and `t` = 20 `a`s then a `b`. The answer is
`C(25, 20)` = 53,130, because the `b` must come from position 25. But `ways[20]`, the ways to
spell twenty `a`s, ends at `C(999, 20)`, about 3.3 × 10^41, which overflows even 64 bits.

- **Python**: integers grow as needed, so nothing to do.
- **Java**: `int` arithmetic wraps around modulo 2^32. Since the only operation is addition,
  every entry stays correct modulo 2^32, and the answer, which is below 2^31, comes out exact.
  Using `long` doesn't help, and isn't needed.
- **C++**: signed overflow is undefined behaviour, even for `long long`. Use `unsigned` (or
  `uint64_t`), which wraps by definition, and convert at the end.

> **Pitfall.** Using `double` to "avoid overflow" is wrong too: once a count passes 2^53 it
> loses precision, and the errors can flow into the final answer.

## Complexity

- **Time: O(len(s) × len(t))**, one step per letter pair: at most 1,000,000.
- **Space: O(len(t))** for one row. The memoized recursion uses O(len(s) × len(t)) for the memo,
  plus up to `len(s)` frames of call stack.

## Pitfalls and variations

- **`j` upwards in the one-row version**: a letter of `s` gets used twice in one way.
- **`ways[0] = 1`**: the empty prefix of `t` has one way. With 0 there, nothing is ever counted.
- **`t` longer than `s`**: the table gives 0 by itself, and checking first saves the work.
- **Speed-up for long inputs**: for each letter, precompute the positions where it occurs in `t`
  (in decreasing order) and update only those `j`. It's the same worst case, but much faster on
  ordinary text.
- **Is `t` a subsequence of `s`** at all? That's a greedy two-pointer scan, O(len(s)): no
  counting needed.
- **Count the distinct subsequences of `s`** (as strings, not position sets) is a different DP:
  each new letter doubles the count, minus the subsequences already ending with that letter.
- **Related tables**: [Longest Common Subsequence](#/algo/problem/a09_longest_common_subsequence)
  and [Edit Distance](#/algo/problem/a265_edit_distance) fill the same kind of grid, with `max`
  or `min` instead of a sum.
