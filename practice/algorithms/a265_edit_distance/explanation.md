## Understand the problem

We want the fewest single-letter inserts, deletes and replacements that turn `word1` into
`word2`. This number is the Levenshtein distance, which spell checkers and DNA comparison are
built on. Only the count is returned.

| `word1` | `word2` | Answer | Edits |
|---|---|---|---|
| `"cart"` | `"march"` | 3 | replace `c`→`m`, replace `t`→`c`, insert `h` |
| `"abc"` | `""` | 3 | delete everything |
| `"stone"` | `"tones"` | 2 | delete the first `s`, insert one at the end |
| `""` | `""` | 0 | nothing to do |
| `"cat"` | `"cut"` | 1 | one replacement |
| `"abcde"` | `"bcdea"` | 2 | move the `a`: a delete and an insert |

The third and last rows show why comparing position by position doesn't work: one extra letter
at the front shifts everything after it. Edits at different places interact.

## Brute force: try all three edits

Compare the first letters, `word1[i]` and `word2[j]`, of what's left of each word:

- **They match.** Keep them and move both pointers. Spending an edit here never helps.
- **They differ.** The first edit fixes this position somehow: **replace** `word1[i]` with
  `word2[j]` (both move on), **delete** `word1[i]` (only `i` moves), or **insert** `word2[j]` in
  front of it (only `j` moves). We don't know which is best, so try all three.

When one word is used up, the rest of the other costs one edit per letter.

```python
def dist(i: int, j: int) -> int:  # edits to turn word1[i:] into word2[j:]
    if i == len(word1):
        return len(word2) - j  # insert the rest of word2
    if j == len(word2):
        return len(word1) - i  # delete the rest of word1
    if word1[i] == word2[j]:
        return dist(i + 1, j + 1)  # keep the matching letter
    return 1 + min(
        dist(i + 1, j + 1),  # replace
        dist(i + 1, j),  # delete
        dist(i, j + 1),  # insert
    )


answer = dist(0, 0)
```

Every mismatch branches three ways, so on two strings with nothing in common the calls grow
like 3^(m + n). Here are the first levels for `"ab"` and `"cd"`. The state `dist(1, 1)` is
reached three times, by a replace, or by a delete and an insert in either order:

```mermaid
flowchart TD
  A["dist(0, 0)"] -->|replace| B["dist(1, 1)"]
  A -->|delete| C["dist(1, 0)"]
  A -->|insert| D["dist(0, 1)"]
  C -->|insert| E["dist(1, 1)"]
  D -->|delete| F["dist(1, 1)"]
  C -->|replace| G["dist(2, 1)"]
  D -->|replace| H["dist(1, 2)"]
  class E,F warn
```

## The key insight: the state is (i, j)

The cost of finishing depends only on how much of each word is left, not on the edits so far. So
the memo key is the pair `(i, j)`
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)), and there are
only `(m + 1) × (n + 1)` pairs: about 250,000 for two 500-letter words. Storing each answer the
first time makes the recursion **O(m × n)**, with a call stack at most `m + n` deep.

## Bottom-up: a grid of prefixes

As a table, it's usual to work on prefixes
([two sequences and grids](#/algo/learn/dynamic-programming/two-sequences-and-grids)):
`dp[i][j]` is the fewest edits that turn `word1[:i]` into `word2[:j]`, and the last letters
decide. Each move in the grid is one kind of step:

- **diagonal** from `dp[i - 1][j - 1]`: keep the letter if `word1[i - 1] == word2[j - 1]` (free),
  otherwise replace it (1);
- **down** from `dp[i - 1][j]`: delete `word1[i - 1]` (1);
- **right** from `dp[i][j - 1]`: insert `word2[j - 1]` (1).

The first row is `0, 1, 2, ...` (build `word2[:j]` from nothing with `j` inserts) and the first
column likewise (delete all `i` letters). For Example 1, `"cart"` down the side and `"march"`
across the top:

```grid
collabels: ∅ m a r c h
rowlabels: ∅ c a r t
0 1 2 3 4 5
1 _ _ _ _ _
2 _ _ _ _ _
3 _ _ _ _ _
4 _ _ _ _ _
caption: from or to an empty prefix: one insert or delete per letter
---
collabels: ∅ m a r c h
rowlabels: ∅ c a r t
0 1 2 3 4 5
1 1 2 3 3 4
2 2 1 2 3 4
3 3 2 1 _ _
4 _ _ _ _ _
highlight: 2,2 3,3
caption: "r" = "r": dp[3][3] = dp[2][2] = 1, free along the diagonal
---
collabels: ∅ m a r c h
rowlabels: ∅ c a r t
0 1 2 3 4 5
1 1 2 3 3 4
2 2 1 2 3 4
3 3 2 1 2 3
4 4 3 2 2 _
highlight: 3,3 3,4 4,3 4,4
caption: "t" vs "c": 1 + min(replace 1, delete 2, insert 2) = 2
---
collabels: ∅ m a r c h
rowlabels: ∅ c a r t
0 1 2 3 4 5
1 1 2 3 3 4
2 2 1 2 3 4
3 3 2 1 2 3
4 4 3 2 2 3
path: 0,0 1,1 2,2 3,3 4,4 4,5
caption: 3 edits. Read back: replace c, keep a and r, replace t, insert h
```

Each row reads only the row above and itself, so two rows are enough.

## The solution

```solution
```

Why it's correct: any edit sequence for the two prefixes, lined up letter by letter, ends in one
of four ways: the last letters are kept together, replaced, the last letter of `word1` is
deleted, or the last letter of `word2` is inserted. Each way costs its own step plus a best
answer for smaller prefixes, which the table already holds, so the minimum over them is the best
overall. Keeping matching letters is always at least as good as editing them.

## Complexity

- **Time: O(m × n)**, one O(1) cell each: 250,000 for two 500-letter words.
- **Space: O(n)** with two rows (put the shorter word along the columns for O(min(m, n))). The
  memoized recursion takes O(m × n) for the memo and O(m + n) of call stack.

## Pitfalls and variations

- **Base cases.** The first row and column are `0, 1, 2, ...`, not zeros: that's the difference
  from [Longest Common Subsequence](#/algo/problem/a09_longest_common_subsequence)'s table.
- **Adding 1 on a match.** Equal letters cost nothing: take the diagonal as it is.
- **Mixing up the directions.** Down is a delete and right is an insert (for `word1` into
  `word2`). Since all three cost 1 the count is the same either way, but reconstructed edits
  would call a delete an insert.
- **Only inserts and deletes** (no replace): the answer is `m + n - 2 × LCS(word1, word2)`.
- **Different costs per operation**: put the costs into the same three-way `min`.
- **One edit apart?** A common screening question: no table needed. Walk both strings until the
  first mismatch, then compare the rests (skip one letter of the longer word, or of both when
  the lengths are equal) in O(n).
- **Swapping two adjacent letters as one edit** (Damerau–Levenshtein): add a fourth option,
  `dp[i - 2][j - 2] + 1`, when the last two letters are swapped.
- **Return the edits**: keep the whole table and walk back from `(m, n)`, choosing a neighbour
  that explains the cell's value, as the path in the last diagram does.
- **Related**: [Interleaving String](#/algo/problem/a262_interleaving_string) and
  [Distinct Subsequences](#/algo/problem/a264_distinct_subsequences) fill the same kind of grid.
