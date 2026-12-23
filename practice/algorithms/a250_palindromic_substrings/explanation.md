## Understand the problem

Count the pairs `(i, j)` with `i <= j` for which `s[i..j]` reads the same both ways. Equal
substrings at different positions count separately, and every single letter is a palindrome, so
the answer is at least `len(s)`.

| `s` | Answer | The palindromes |
|---|---|---|
| `"tool"` | 5 | `t`, `o`, `o`, `l`, `oo` |
| `"level"` | 7 | five letters, `eve`, `level` |
| `"aaaa"` | 10 | 4 + 3 + 2 + 1: every substring |
| `"abcdefg"` | 7 | only the letters |
| `"abccba"` | 9 | six letters, `cc`, `bccb`, `abccba` |

A string of one repeated letter is the extreme: all n(n + 1)/2 substrings are palindromes, so the
count itself grows like n² (3,126,250 for 2,500 letters).

## Brute force: check every substring

```python
count = 0
for i in range(len(s)):
    for j in range(i, len(s)):
        sub = s[i : j + 1]
        if sub == sub[::-1]:
            count += 1
```

There are about n²/2 substrings, and copying, reversing and comparing one takes up to n steps:
**O(n³)** time. For 2,500 letters that's over 3 million substrings averaging 800 letters each,
more than a second in Python even though the slicing runs in C. The large tests are sized to
reject it.

It also repeats itself: checking `"xevex"` compares the inner `"eve"` again, although `"eve"` was
already checked as a substring of its own.

## The key insight: a palindrome is a palindrome plus a matching pair

`s[i..j]` is a palindrome exactly when its end letters match **and** the inside `s[i+1..j-1]` is
a palindrome. An inside of length 0 or 1 always is. So if the answers for shorter substrings are
already known, each longer one costs a single comparison. That is a
[bottom-up table](#/algo/learn/dynamic-programming/bottom-up-tables) over two indices, like the
[grid DPs](#/algo/learn/dynamic-programming/two-sequences-and-grids), except that both indices
run over the same string: `pal[i][j]` for the substring from `i` to `j`, filled in order of
length. For `s = "level"` (row = start `i`, column = end `j`, `?` = not filled yet):

```grid
collabels: l e v e l
rowlabels: l e v e l
T ? ? ? ?
_ T ? ? ?
_ _ T ? ?
_ _ _ T ?
_ _ _ _ T
caption: length 1: every letter is a palindrome
---
collabels: l e v e l
rowlabels: l e v e l
T F F ? ?
_ T F T ?
_ _ T F F
_ _ _ T F
_ _ _ _ T
highlight: 1,3
path: 2,2 1,3
caption: lengths 2 and 3: pal[1][3] = (e == e) and pal[2][2], so "eve" is one
---
collabels: l e v e l
rowlabels: l e v e l
T F F F T
_ T F T F
_ _ T F F
_ _ _ T F
_ _ _ _ T
highlight: 0,4
path: 2,2 1,3 0,4
caption: pal[0][4] = (l == l) and pal[1][3]: "level". 7 T cells in all
```

The answer is the number of `T` cells. In code:

```python
n = len(s)
pal = [[False] * n for _ in range(n)]
count = 0
for length in range(1, n + 1):
    for i in range(n - length + 1):
        j = i + length - 1
        if s[i] == s[j] and (length <= 2 or pal[i + 1][j - 1]):
            pal[i][j] = True
            count += 1
return count
```

That's **O(n²) time and O(n²) space**: about 3 million cells for 2,500 letters, which Python
fills in a fraction of a second. It passes the tests and is a fine answer in an interview. The
usual follow-up is to drop the table.

## Expanding around centers walks the same table

Look at the path in the last frame: `pal[2][2] → pal[1][3] → pal[0][4]`. Each cell needs only the
one before it on its diagonal, which shares its center. So the table splits into independent
chains, one per center, and a chain can stop at its first `F`: a mismatch at the ends of
`s[i..j]` makes every longer substring around the same center a non-palindrome too.

A string of n letters has n letter centers (odd lengths) and n - 1 gap centers (even lengths),
2n - 1 in all. From each, move two
[pointers](#/algo/learn/patterns/two-pointers) outwards while the letters match, and count one
palindrome per step. In `"level"`, from the `v`:

```array
label: s
values: l e v e l
pointers: lo=2 hi=2
highlight: 2
caption: lo = hi = 2: "v" (count 1)
---
label: s
values: l e v e l
pointers: lo=1 hi=3
highlight: 1..3
caption: s[1] == s[3]: "eve" (count 2)
---
label: s
values: l e v e l
pointers: lo=0 hi=4
highlight: 0..4
caption: s[0] == s[4]: "level" (count 3). lo is at the start, so stop
```

And a gap center, between the two o's of `"tool"`:

```array
label: s
values: t o o l
pointers: lo=1 hi=2
highlight: 1 2
caption: s[1] == s[2]: "oo" (count 1)
---
label: s
values: t o o l
pointers: lo=0 hi=3
highlight: 1 2
caption: s[0] != s[3] (t, l): stop. Nothing longer around this gap
```

Every palindrome is found exactly once, from its own center, at the step where `lo` and `hi`
reach its ends.

## The solution

```solution
```

Numbering the centers `0 .. 2n - 2` handles both kinds in one loop: an even number `2k` is the
letter `k` (`lo = hi = k`), an odd number `2k + 1` is the gap after letter `k`
(`lo = k, hi = k + 1`). Calling a helper twice per index, `expand(i, i)` and `expand(i, i + 1)`,
is just as good.

**Why it's correct.** Fix a center. The substrings around it are nested, each one the previous
plus one letter on each side, and by the key insight each is a palindrome exactly when the
previous one is and its new end letters match. So the matching steps are exactly the palindromes
around that center, and the first mismatch ends them. Every palindrome has exactly one center,
so each is counted once.

## Complexity

- **Time: O(n²) in the worst case.** On `"aaaa..."` every one of the n(n + 1)/2 substrings is a
  palindrome and costs one step. The count itself is that large, so no method that finds
  palindromes one at a time can do better. On ordinary text most expansions stop after a step,
  so it's close to O(n), which is why the 2,500-letter random tests take about a millisecond.
- **Space: O(1).** Two pointers and a counter. The table version uses O(n²).

## Pitfalls and variations

- **Forgetting even lengths.** Only expanding from letters misses `"oo"`, `"abba"` and every
  other even palindrome.
- **Counting distinct palindromes.** This problem counts by position. For distinct ones, put each
  `(lo, hi)` match's text in a set; a palindromic tree (eertree) does it in O(n), but that's
  rarely expected.
- **Slicing inside the loop.** Building `s[lo:hi + 1]` at each step copies letters and brings
  back the extra factor of n. Compare characters by index.
- **Table filled in the wrong order.** `pal[i][j]` reads `pal[i + 1][j - 1]`, so fill by
  increasing length, or with `i` running downwards from `n - 1` and `j` upwards from `i`.
- **The longest palindrome instead of the count** is
  [Longest Palindromic Substring](#/algo/problem/a26_longest_palindromic_substring): the same
  expansion, keeping the widest range.
- **Fewest cuts to split `s` into palindromes**: keep the `pal` table (or the expansion's
  matches) and run a one-dimensional DP over end positions, `cuts[j] = min(cuts[i - 1] + 1)` over
  palindromes `s[i..j]`.
- **O(n) time**: Manacher's algorithm finds the widest palindrome around every center in O(n)
  total, by reusing the mirror image of palindromes already found. The palindromes around a
  center are that widest one and its trimmed copies, so the count is the sum of the half-widths.
  Name it if asked; a full implementation is rarely expected.
