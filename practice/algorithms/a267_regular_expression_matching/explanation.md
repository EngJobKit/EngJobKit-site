## Understand the problem

Read the pattern as a list of **elements**: a letter or a `.`, each optionally followed by a star.
`"ab*c"` is three elements, `a`, `b*` and `c`. An element without a star matches exactly one
character; an element with a star matches zero or more characters, each of which it must match.
The star belongs to the one element before it, so `ab*` means "a, then any number of b", never
"any number of ab".

| `s` | `p` | Answer | Why |
|---|---|---|---|
| `"abbbc"` | `"ab*c"` | true | `b*` takes `"bbb"` |
| `"abcd"` | `"ab*c"` | false | the `d` is left over: the whole string must match |
| `""` | `"q*r*"` | true | both stars take zero copies |
| `"aaa"` | `"a*aa"` | true | `a*` takes one `a`, not all three |
| `"abab"` | `"ab*"` | false | the star repeats only the `b` |
| `"xaxbxc"` | `"x.*c"` | true | `.*` takes `"axbx"` |
| `"a"` | `""` | false | an empty pattern matches only the empty string |

Edge cases to settle before coding: either string can be empty, and an empty string still
matches a pattern made only of starred elements. A `.` alone needs exactly one character.

Python's `re.fullmatch(p, s)` answers this in one line, and so does the regex library of most
languages. In an interview that isn't an answer: the question is to write the matcher, and the
interviewer expects the dynamic program below. (It wouldn't even be fast: Python's `re` backtracks,
and takes seconds on some of the hidden tests.)

## Brute force: backtracking

Match from the front. Let `match(i, j)` say whether `s[i:]` matches `p[j:]`. The first element of
the rest of the pattern is `p[j]`, and whether it has a star is decided by `p[j + 1]`, so the code
always looks one character ahead:

- **No star.** `p[j]` must match `s[i]` (equal, or a `.`), and then `match(i + 1, j + 1)`.
- **A star.** Two ways to continue, and we can't tell which is right, so try both:
  - use the element **zero times**: skip it and its star, `match(i, j + 2)`;
  - use it **once more**: if `p[j]` matches `s[i]`, consume `s[i]` and stay on the same element,
    `match(i + 1, j)`, so the star can take another copy or stop next time.
- **Pattern used up.** It's a match only if the string is used up too.

```python
def match(i: int, j: int) -> bool:
    if j == len(p):
        return i == len(s)
    first = i < len(s) and p[j] in (s[i], ".")  # p[j] matches the next character
    if j + 1 < len(p) and p[j + 1] == "*":
        return match(i, j + 2) or (first and match(i + 1, j))
    return first and match(i + 1, j + 1)


answer = match(0, 0)
```

Trying both is essential. A star that greedily takes everything it can fails Example 4: `a*`
would swallow all of `"aaa"` and leave nothing for `aa`. A star that always takes as little as
possible fails `"abbbc"` against `"ab*c"`. Only trying both is right.

But trying both is also what makes it slow. With `s = "aa"` and `p = "a*a*b"`, two different
routes reach the same question `match(1, 2)` ("does `"a"` match `"a*b"`?"), and the
highlighted calls redo work already done:

```mermaid
flowchart TD
  A["match(0, 0)"] -->|zero| B["match(0, 2)"]
  A -->|one more| C["match(1, 0)"]
  B -->|zero| D["match(0, 4): b vs a, false"]
  B -->|one more| E["match(1, 2)"]
  C -->|zero| F["match(1, 2)"]
  C -->|one more| G["match(2, 0)"]
  F -->|zero| H["match(1, 4)"]
  F -->|one more| I["match(2, 2)"]
  class F,H,I warn
```

With `n` copies of `a` and `k` copies of `a*` followed by a `b`, the answer is false, and the
recursion tries every way of sharing the `a`s among the stars before it gives up: `C(n + k - 1,
k - 1)` ways. For 200 `a`s and 20 stars that's about 10^27. Plain backtracking is
**exponential**.

## The key insight: the state is just (i, j)

Ask the memo question: what does a call need to know to finish? Only where it is in each string.
How earlier stars shared out the characters doesn't matter once we're at `(i, j)`. So there are
only `(m + 1) × (n + 1)` different calls, with `m = len(s)` and `n = len(p)`: the two-pointer
kind of key ([two sequences and grids](#/algo/learn/dynamic-programming/two-sequences-and-grids)).
Memoize the recursion on `(i, j)`
([helper plus memo](#/algo/learn/dynamic-programming/top-down-helper-plus-memo)):

```python
from functools import cache


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        @cache
        def match(i: int, j: int) -> bool:
            if j == len(p):
                return i == len(s)
            first = i < len(s) and p[j] in (s[i], ".")
            if j + 1 < len(p) and p[j + 1] == "*":
                return match(i, j + 2) or (first and match(i + 1, j))
            return first and match(i + 1, j + 1)

        return match(0, 0)
```

Each state does O(1) work, so this is **O(m × n)**. Every call moves `i` or `j` forward, so the
recursion is at most `m + n` calls deep: about 1,000 at the limits, which Python handles but which
is near the edge for Java and C++ in the browser. The table below avoids recursion altogether.

## Bottom-up: fill the table from the corner

Lay the memo out as a table: `matches[i][j]` is whether `s[i:]` matches `p[j:]`. Rows follow `s`,
columns follow `p`, and the extra last row and column (`∅`) stand for an empty rest. Every cell
reads cells below it or to its right, so fill from the bottom-right
([bottom-up tables](#/algo/learn/dynamic-programming/bottom-up-tables)). For Example 4,
`s = "aaa"` and `p = "a*aa"`:

```grid
collabels: a * a a ∅
rowlabels: a a a ∅
_ _ _ _ F
_ _ _ _ F
_ _ _ _ F
F _ F F T
highlight: 3,4
caption: the empty pattern matches only an empty rest of s; then fill row ∅
---
collabels: a * a a ∅
rowlabels: a a a ∅
_ _ _ _ F
T _ T F F
F _ F T F
F _ F F T
highlight: 1,0 1,2
caption: matches[1][0] = matches[1][2]: "aa" matches "aa", so a* takes nothing
---
collabels: a * a a ∅
rowlabels: a a a ∅
T _ F F F
T _ T F F
F _ F T F
F _ F F T
path: 0,0 1,0 1,2 2,3 3,4
caption: a* takes one a (down), stops (two right), then a and a match
```

The last row matters: with nothing left of `s`, a pattern still matches if every element left is
starred, which the zero-copies rule (`matches[m][j] = matches[m][j + 2]`) works out by itself.
The `*` column is never read, because every move jumps over a star together with its element.

Reading the path: a move **down** consumes a character with the starred element (stay on it), a
jump of **two to the right** drops the starred element, and a **diagonal** step matches a plain
element.

## The solution

```solution
```

Why it's correct: `matches[i][j]` follows the three cases exactly. With no star, the first
characters must match and the rests must match. With a star, any match either uses the element
zero times (then `p[j + 2:]` matches all of `s[i:]`) or uses it at least once (then it matches
`s[i]`, and `p[j:]`, star included, matches `s[i + 1:]`). Both cells it reads are already filled,
because they are below it or to its right.

What to watch for:

- **Look ahead for the star.** The decision at `j` depends on `p[j + 1]`. Checking `p[j] == '*'`
  means you've already treated `p[j - 1]` as a plain letter.
- **Fill the last row.** Starting the outer loop at `m - 1` instead of `m` leaves
  `matches[m][j]` false for patterns like `x*y*`, so `""` against `"q*r*"` fails.
- **Bounds.** `first` must check `i < m` before reading `s[i]`, and `j + 1 < n` before reading
  `p[j + 1]`.

## Complexity

- **Time: O(m × n).** Each of the `(m + 1)(n + 1)` cells is filled once with O(1) work: about
  250,000 cells for two 500-character strings.
- **Space: O(m × n)** for the table. Row `i` reads only rows `i` and `i + 1`, so two rows of
  length `n + 1` are enough: O(n) space. The memoized recursion uses O(m × n) for the memo plus up
  to `m + n` stack frames.

## Pitfalls and variations

- **Greedy stars.** Taking as many copies as possible (or as few) is wrong in general: Example 4
  breaks the first, `"abbbc"` against `"ab*c"` the second.
- **Partial matches.** `"abc"` doesn't match `"bc"`: the pattern is anchored at both ends. If an
  interviewer wants "matches anywhere", put `.*` in front of and behind the pattern.
- **Star as "one or more".** `b*` includes zero copies, which is how `"a*b"` matches `"b"`.
- **Wildcard matching**, the follow-up most often asked: `?` matches any one character and `*`
  matches any sequence on its own (not tied to a previous element). Same table, simpler moves:
  for `*`, `matches[i][j] = matches[i][j + 1] or (i < m and matches[i + 1][j])`.
- **More operators.** `x+` (one or more) is `xx*`, and `x?` (zero or one) adds a "consume and move
  on" choice. Each new operator is a new case in the same `(i, j)` recurrence.
- **How real engines avoid blowups.** Engines like RE2 and Go's `regexp` simulate the pattern as a
  set of states over the string, never backtracking: O(m × n), the same bound as this table.
  Backtracking engines (Python, Java, JavaScript) can take exponential time on patterns like
  `(a*)*b`, which is why untrusted patterns are a known denial-of-service risk.
