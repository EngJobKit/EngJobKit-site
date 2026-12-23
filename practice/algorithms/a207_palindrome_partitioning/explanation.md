## Understand the problem

Between each pair of neighboring letters we either cut or don't. A string of `n` letters has
`n - 1` such gaps, so there are 2ⁿ⁻¹ ways to cut it, and the answer keeps those in which every
piece is a palindrome.

For `s = "aabcb"` the palindromes longer than one letter are `"aa"` and `"bcb"`. Each can be kept
whole or cut into letters, so there are 2 × 2 = 4 answers:

| Pieces | Gaps cut (between letters 1-2, 2-3, 3-4, 4-5) |
|---|---|
| `a, a, b, c, b` | all four |
| `aa, b, c, b` | all but the first |
| `a, a, bcb` | the first two |
| `aa, bcb` | only the second |

Things to say out loud:

- **There is always at least one answer**: every letter on its own.
- **The answer can be exponential.** In `"aaaa"` every piece is a palindrome, so all 2³ = 8 ways
  to cut it count. Sixteen equal letters give 32,768 answers, which is why the tests keep the
  answer under about a thousand.
- **The order of the pieces is fixed** by the string, but the answers themselves can come in any
  order.

## Brute force: every set of cuts, then check the pieces

Number the gaps `0` to `n - 2` and treat each number from 0 to 2ⁿ⁻¹ - 1 as a set of cuts, one
bit per gap. Cut the string there and keep the result if every piece is a palindrome:

```python
def partition(self, s: str) -> list[list[str]]:
    n = len(s)
    out = []
    for mask in range(1 << (n - 1)):
        pieces, start = [], 0
        for gap in range(n - 1):
            if mask >> gap & 1:  # cut between letters gap and gap + 1
                pieces.append(s[start : gap + 1])
                start = gap + 1
        pieces.append(s[start:])
        if all(p == p[::-1] for p in pieces):
            out.append(pieces)
    return out
```

It's correct, and when nearly every cut works (`"aaaa..."`) nothing can do much better, since
the answers have to be written out. But it pays the full 2ⁿ⁻¹ even when almost nothing works.
For `"abcdefghijklmnop"`, with no palindrome longer than a letter, it builds and checks 32,768
ways to return one. Most of them fail on their **first** piece, and the brute force can't tell
until it has built them all.

## The key insight: cut off a palindromic prefix, then recurse

Choose the pieces from left to right. The first piece is a prefix of `s`, and only a prefix that
is a palindrome can start an answer. After it, the rest of the string is the same problem again.
So a call gets `start`, the index where the next piece begins, tries every `end`, and recurses
only when `s[start..end]` is a palindrome. A prefix that fails is never extended, and the whole
subtree below it is skipped.

The search for `"aabcb"`. Each node shows the pieces so far and what is left; the edges are the
pieces, and the green nodes are answers:

```mermaid
flowchart TD
  R["(nothing yet)<br/>aabcb left"] -->|a| A["a<br/>abcb left"]
  R -->|aa| B["aa<br/>bcb left"]
  A -->|a| AA["a, a<br/>bcb left"]
  AA -->|b| AAB["a, a, b<br/>cb left"]
  AA -->|bcb| F1["a, a, bcb"]:::good
  AAB -->|c| AABC["a, a, b, c<br/>b left"]
  AABC -->|b| F2["a, a, b, c, b"]:::good
  B -->|b| BB["aa, b<br/>cb left"]
  B -->|bcb| F3["aa, bcb"]:::good
  BB -->|c| BBC["aa, b, c<br/>b left"]
  BBC -->|b| F4["aa, b, c, b"]:::good
```

`"aab"`, `"aabc"`, `"ab"`, `"bc"` and the other failing prefixes don't appear: the loop tests them
and moves on. On `"abcdefghijklmnop"` the search makes 17 calls, one per position, instead of
building 32,768 cuttings.

## Checking palindromes once

Each call tests several substrings, and the same substring is tested in many branches: `"bcb"`
above is checked under `a, a` and again under `aa`. Testing with two pointers costs up to `n`
steps each time. Since there are only n² substrings, answer all of them first, in a table:
`pal[i][j]` is true when `s[i..j]` is a palindrome.

A substring is a palindrome when its two end letters match and its inside is a palindrome too.
An inside of zero or one letters always is:

```python
pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])
```

`pal[i][j]` reads `pal[i + 1][...]`, the row below, so fill the rows from the bottom up, `i` from
`n - 1` down to 0. Here is the table for `"aabcb"` (1 means palindrome):

```grid
collabels: a a b c b
rowlabels: a a b c b
1 1 0 0 0
_ 1 0 0 0
_ _ 1 0 1
_ _ _ 1 0
_ _ _ _ 1
highlight: 0,1 2,4
caption: pal[i][j]: row i, column j. "aa" and "bcb" are the long ones
```

The highlighted `pal[2][4]` is "bcb": `s[2] == s[4]` (both `b`) and the inside, `pal[3][3]`
(`c`), is a palindrome. This is a small [bottom-up table](#/algo/learn/dynamic-programming/bottom-up-tables),
the same one [Longest Palindromic Substring](#/algo/problem/a26_longest_palindromic_substring)
can be built from.

## The solution

```solution
```

**Why it's correct.** Every answer is found: its first piece is a palindromic prefix, so the
first call tries it, and the call for the rest of the string tries the second piece, and so on
until `start` reaches the end. Nothing is found twice: two different answers differ in where
some piece ends, so they leave some call by different `end` values.

**What to watch.** The piece is `s[start:end + 1]`, `end` included. A path is complete when
`start == len(s)`, not when it reaches the last letter.

## Complexity

- **Time: O(n · 2ⁿ) in the worst case.** For `"aaaa..."` all 2ⁿ⁻¹ cuttings are answers, and each
  is copied in O(n); the table makes every check O(1), so the search does O(n) work per call. The
  table itself is O(n²). When few substrings are palindromes the search is far smaller than the
  worst case, because failing prefixes are never extended.
- **Space: O(n²)** for the table, plus O(n) for the path and the call stack, besides the output.

Without the table the search is still correct and only a factor of `n` slower. With `n` at most
16 the tests can't tell the two apart, but the table is what an interviewer hopes to see after
the search works.

## Pitfalls and variations

- **Filling the table top-down by rows.** With `i` going up, `pal[i + 1][j - 1]` hasn't been
  computed yet when `pal[i][j]` reads it, and `"bcb"` comes out as not a palindrome.
- **`s[start:end]` instead of `s[start:end + 1]`** drops the last letter of every piece, and
  produces empty pieces.
- **Storing `path` instead of a copy**: every answer ends up as the same empty list.
- **Follow-up: the fewest cuts.** Don't list anything: `cuts[j]`, the fewest cuts for
  `s[0..j]`, is 0 if `pal[0][j]`, and otherwise `1 + min(cuts[i - 1])` over the `i` with
  `pal[i][j]`. That's O(n²) with the same table.
- **Follow-up: how many ways?** `ways[j]` = the sum of `ways[i]` over the palindromic `s[i:j]`,
  with `ways[0] = 1`: a [one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)
  like [Decode Ways](#/algo/problem/a34_decode_ways).
- **Follow-up: cut into words from a dictionary** instead of palindromes. The same search, with
  "is this piece a word?" as the test, is the listing version of
  [Word Break](#/algo/problem/a19_word_break).
