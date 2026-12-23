## Understand the problem

We need to decide whether `s3` can be dealt out letter by letter into two piles that spell `s1`
and `s2`, each in order. Only yes or no is returned.

| `s1` | `s2` | `s3` | Answer | Why |
|---|---|---|---|---|
| `"abc"` | `"xy"` | `"axbyc"` | True | alternate: a, x, b, y, c |
| `"aab"` | `"aac"` | `"aacaab"` | True | all of `s2`, then all of `s1` |
| `"ab"` | `"cd"` | `"adcb"` | False | `d` before `c` breaks the order of `s2` |
| `""` | `"q"` | `"q"` | True | an empty string takes no letters |
| `"ab"` | `"c"` | `"abcd"` | False | 2 + 1 letters can't make 4 |
| `"abc"` | `"abc"` | `"abcbac"` | False | the second `a` has no `b` after it |

The lengths must add up: `len(s1) + len(s2) == len(s3)`. Check that first, because the rest of
the algorithm assumes it.

## Why reading greedily fails

Walk along `s3`. Each letter must be the next unused letter of `s1` or of `s2`. When only one of
them matches, there's no choice. The trouble is when both match. On Example 2, preferring `s1`
takes its two `a`s, and then the `c` matches neither `s1` (which offers `b`) nor `s2` (which
offers `a`):

```array
label: s3
values: a a c a a b
highlight: 0 1
pointers: k=2
caption: two a's taken from s1: c is neither s1's next letter (b) nor s2's (a)
---
label: s3
values: a a c a a b
highlight: 3 4 5
caption: the right split: s2 = "aac" first, then s1 = "aab" (highlighted)
```

Preferring `s2` fails on other inputs, by symmetry. No fixed rule works, so we must be able to
try both.

## Brute force: try both strings

Say `i` letters of `s1` and `j` letters of `s2` are used. Then exactly `i + j` letters of `s3`
are used, and the next one is `s3[i + j]`:

```python
def can(i: int, j: int) -> bool:  # can s1[i:] and s2[j:] make s3[i + j:]?
    if i == len(s1) and j == len(s2):
        return True  # everything is used up together
    k = i + j  # the next letter of s3
    if i < len(s1) and s1[i] == s3[k] and can(i + 1, j):
        return True  # it came from s1
    return j < len(s2) and s2[j] == s3[k] and can(i, j + 1)  # it came from s2


answer = len(s1) + len(s2) == len(s3) and can(0, 0)
```

When both strings match at almost every step, this explores almost every interleaving: up to
`C(m + n, m)` paths, about 9 × 10^58 for two 100-letter strings. With `s1 = "a"*99 + "b"`,
`s2 = "a"*99 + "c"` and `s3 = "a"*99 + "bc" + "a"*99` (the answer is False), every way of
taking the first 99 `a`s is tried before giving up. And many paths meet: taking `a` from `s1`
then `a` from `s2` leads to the same `(1, 1)` as the other order.

```mermaid
flowchart TD
  A["can(0, 0)"] -->|"a from s1"| B["can(1, 0)"]
  A -->|"a from s2"| C["can(0, 1)"]
  B -->|"a from s1"| D["can(2, 0)"]
  B -->|"a from s2"| E["can(1, 1)"]
  C -->|"a from s1"| F["can(1, 1)"]
  C -->|"a from s2"| G["can(0, 2)"]
  class F warn
```

## The key insight: the state is just (i, j)

Where we are in `s3` isn't extra information: it's always `i + j`. So the pair `(i, j)` is the
whole state ([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)),
and there are only `(m + 1) × (n + 1)` pairs, at most 101 × 101. Memoizing `can(i, j)` makes it
**O(m × n)**. The recursion goes at most `m + n` = 200 calls deep.

## Bottom-up: paths through a grid

Lay the states out as a grid ([two sequences and grids](#/algo/learn/dynamic-programming/two-sequences-and-grids)).
`dp[i][j]` says whether `s1[:i]` and `s2[:j]` can be interleaved into `s3[:i + j]`. Rows follow
`s1` and columns follow `s2`. A step **down** uses the next letter of `s1`, a step **right** the
next letter of `s2`, and a step is allowed only if that letter equals the next letter of `s3`. So
an interleaving is a path from the top-left corner to the bottom-right one:

```
dp[0][0] = True
dp[i][j] = (dp[i - 1][j] and s1[i - 1] == s3[i + j - 1])    # down: the letter came from s1
        or (dp[i][j - 1] and s2[j - 1] == s3[i + j - 1])    # right: it came from s2
```

For Example 1, `s1 = "abc"`, `s2 = "xy"`, `s3 = "axbyc"` (T for true, F for false):

```grid
collabels: ∅ x y
rowlabels: ∅ a b c
T F F
T _ _
F _ _
F _ _
caption: top row: does s3 start with s2[:j]? Left column: with s1[:i]?
---
collabels: ∅ x y
rowlabels: ∅ a b c
T F F
T T F
F T _
F _ _
highlight: 1,1 2,1
caption: dp[2][1]: from dp[1][1] by a step down, since s1's "b" = s3[2]
---
collabels: ∅ x y
rowlabels: ∅ a b c
T F F
T T F
F T T
F F T
path: 0,0 1,0 1,1 2,1 2,2 3,2
caption: the path down, right, down, right, down spells a, x, b, y, c
```

The bottom-right cell is the answer. Each cell reads only the cell above and the cell to its
left, so we can keep a single row. When `row[j]` is about to be updated it still holds the value
from the row above, and `row[j - 1]` already holds the new value to the left. That gives the
follow-up's O(len(s2)) memory.

## The solution

```solution
```

The `or` is the whole point: when both strings offer the right letter, the table keeps both
possibilities alive instead of committing to one, which is exactly where greedy went wrong.

## Complexity

- **Time: O(m × n)**, one O(1) cell per pair: at most 10,000 cells.
- **Space: O(n)** for the single row (put the shorter string in the columns for O(min(m, n))).
  The memoized recursion uses O(m × n) for the memo plus up to `m + n` frames of call stack.

## Pitfalls and variations

- **No length check.** Without it, the table can say True when `s3` has extra letters at the end
  (all of `s1` and `s2` used, more of `s3` left), or the index `i + j - 1` can run past the end.
- **Greedy matching**, preferring one string: Example 2 defeats preferring `s1`.
- **`if`/`else` instead of `or`.** Checking "came from `s1`" and only trying `s2` when the letter
  doesn't match `s1` is the greedy bug again in table form.
- **Off by one.** `dp[i][j]` covers `s3[:i + j]`, so its last letter is `s3[i + j - 1]`, while the
  recursion `can(i, j)` looks at the next letter, `s3[i + j]`.
- **Counting letters** is a useful quick reject (`s3` must have exactly the letters of `s1` and
  `s2`), but it can't prove True: Example 3 has the right letters.
- **Return the split**: keep the full table and walk back from `(m, n)`, stepping up or left to a
  True cell whose letter matches. The steps up mark the letters that came from `s1`.
- **Three strings into one**: the state becomes `(i, j, k)`, O(n³) cells. The same "the position
  in the result is the sum" idea removes one index.
- **Related tables**: [Longest Common Subsequence](#/algo/problem/a09_longest_common_subsequence)
  and [Edit Distance](#/algo/problem/a265_edit_distance) walk the same kind of grid, with a
  diagonal step for a match.
