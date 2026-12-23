## Understand the problem

Find the smallest index `i` such that `haystack[i : i + len(needle)] == needle`, or return -1.

| `haystack` | `needle` | Answer | Why |
|---|---|---|---|
| `"banana"` | `"ana"` | 1 | occurrences at 1 and 3 overlap; return the first |
| `"mississippi"` | `"issip"` | 4 | the `"issi"` at 1 is a false start |
| `"abc"` | `"abcd"` | -1 | the needle is longer |
| `"abc"` | `"abc"` | 0 | the whole string |
| `"xxab"` | `"ab"` | 2 | a match ending at the last character |

Ask what to return for an empty needle (0 by convention, as Python's `find` does). Here the needle
has at least one character.

## Brute force: try every start

Line the needle up at each start `i` and compare until the first mismatch:

```python
def strStr(self, haystack: str, needle: str) -> int:
    n, m = len(haystack), len(needle)
    for i in range(n - m + 1):  # the last start that leaves room for the needle
        j = 0
        while j < m and haystack[i + j] == needle[j]:
            j += 1
        if j == m:
            return i
    return -1
```

Most starts fail on the first character, so this is fast on ordinary text. The worst case is a
needle that almost matches everywhere: `"aaa...ab"` in `"aaaa...a"` compares nearly all of the
needle at every start, **O((n - m + 1) · m)**, about 25 million steps for n = 10^4 and m = 5,000.

> **Interview tip.** For this problem, this scan (or `haystack.find(needle)`, if built-ins are
> allowed) is what most interviewers accept. The tests can't tell the approaches apart: a scan
> that compares slices (`haystack[i : i + m] == needle`) runs at C speed and handles the worst case
> here in milliseconds, so they check correctness only. Know the O(n + m) algorithm below for the
> follow-up "can you avoid re-reading characters?"

## The key insight: never re-read a matched character

When the scan fails after matching `j` characters, it moves the start by one and re-reads text it
has already matched. But that text is known: it is exactly `needle[:j]`. So the next start worth
trying can be worked out from the needle alone, before the search even begins.

Say `needle = "ababc"` has matched `"abab"` and the next character isn't `c`. Any match starting
inside the matched part must begin with a prefix of the needle that ends where the matched text
ends: a **border** of `"abab"`, a string that is both a proper prefix and a suffix of it. The
longest border is `"ab"`, so slide the needle until its `"ab"` sits under the last `"ab"` of the
text, and carry on with `j = 2`. The text index never moves back. This is the
Knuth-Morris-Pratt (KMP) algorithm.

The longest-border lengths for every prefix of the needle go in a table, `lps` ("longest proper
prefix that is also a suffix"):

```grid
collabels: a b a b c
rowlabels: lps
0 0 1 2 0
highlight: 0,3
caption: lps[3] = 2: "abab" begins and ends with "ab"
```

The search for `"ababc"` in `"abababc"`. The second row is the needle, drawn under the text where
it is currently lined up:

```array
label: text
values: a b a b a b c
pointers: i=4
---
label: needle
values: a b a b c _ _
highlight: 0..3
caption: "abab" matched (j = 4), then text a differs from needle c
---
label: text
values: a b a b a b c
pointers: i=4
---
label: needle
values: _ _ a b a b c
highlight: 2 3
caption: j = lps[3] = 2: the needle's "ab" now sits under the text's last "ab"
---
label: text
values: a b a b a b c
pointers: i=6
---
label: needle
values: _ _ a b a b c
highlight: 2..6
caption: a, b, c match and j reaches 5: the match starts at 6 - 5 + 1 = 2
```

The brute force would have restarted at index 1 and compared the text's `b`, `a`, `b` again.

**Building `lps`** is the same matching loop with the needle against itself: `length` is the
border of the prefix so far. If the next character extends it, the border grows by one. If not,
fall back to the border of the border, `lps[length - 1]`, and try again, down to 0.

## The solution

```solution
```

After a mismatch the `while` loop may fall back several times, and then the `if` tries to extend
the shorter match with the same text character. Only when `j` is 0 and the characters still
differ does the scan give up on `haystack[i]` and move on. The check `j == m` comes right after
`j` grows, so `needle[j]` is never read past the end.

## Complexity

- **Time: O(n + m).** `i` moves forward n times. `j` goes up by at most one per step of `i`, and
  every fallback lowers it by at least one, so there are at most n fallbacks in total: an
  [amortized](#/algo/learn/complexity/amortized-analysis) bound, even though one step can fall back
  many times. Building `lps` is O(m) by the same argument.
- **Space: O(m)** for the `lps` table.

| Approach | Time | Extra space |
|---|---|---|
| Try every start | O((n - m + 1) · m) worst, near O(n) on ordinary text | O(1) |
| KMP | O(n + m) always | O(m) |
| Rabin-Karp (rolling hash) | O(n + m) expected | O(1) |

## Pitfalls and variations

- **`range(n - m + 1)`, not `range(n - m)`:** otherwise a match at the very end is missed. In Java
  and C++, compute `n - m` with signed integers: `haystack.size() - needle.size()` is unsigned in
  C++ and wraps around to a huge number when the needle is longer.
- **Resetting `j` to 0 on a mismatch** instead of falling back through `lps` misses `"aab"` in
  `"aaab"`. After `"aa"` matches and the third `a` fails against `b`, the last `a` read is still a
  one-character match (the border of `"aa"` is `"a"`), but a reset throws it away.
- **Rabin-Karp** (a common alternative): compare a hash of each window with the needle's hash,
  updating the window's hash in O(1) as it slides (subtract the leaving character, multiply, add
  the entering one, all modulo a large prime). Check the characters when the hashes are equal,
  since different strings can collide.
- **All occurrences:** after a match, set `j = lps[m - 1]` and keep scanning instead of returning.
- **Repeated Substring Pattern** (is `s` some block repeated?) falls out of the same table: it is
  when `lps[-1] > 0` and `len(s) % (len(s) - lps[-1]) == 0`.
