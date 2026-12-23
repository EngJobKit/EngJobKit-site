## Understand the problem

Each symbol has a fixed value, and a numeral is the sum of its symbols, except that six pairs
(IV, IX, XL, XC, CD, CM) put a smaller symbol in front of a larger one to mean "the larger minus
the smaller".

| `s` | Answer | Read as |
|---|---|---|
| `"III"` | 3 | 1 + 1 + 1 |
| `"XIV"` | 14 | 10 + (5 - 1): a pair at the end |
| `"XCVIII"` | 98 | (100 - 10) + 5 + 3: a pair at the start |
| `"MMMCMXCIX"` | 3999 | 3000 + 900 + 90 + 9: the largest numeral there is |
| `"I"` | 1 | one symbol |

The input is always valid, so there's no need to reject `"IIII"` or `"IC"`. Ask anyway: whether
you must validate changes the problem a lot (see the variations).

## Brute force: look for the pairs

The direct reading treats the numeral as a sequence of 13 tokens: the seven symbols and the six
pairs. At each position, check whether the next two characters form a pair. If they do, add the
pair's value and skip both; if not, add the single symbol and move on.

```python
PAIRS = {"IV": 4, "IX": 9, "XL": 40, "XC": 90, "CD": 400, "CM": 900}

total, i = 0, 0
while i < len(s):
    if s[i : i + 2] in PAIRS:
        total += PAIRS[s[i : i + 2]]
        i += 2
    else:
        total += VALUE[s[i]]
        i += 1
```

This is already **O(n)** time and O(1) space: there is no slow approach to beat here, and with at
most 15 characters the tests can only check that the answer is right. What an interviewer looks
at is how clean the code is. This version needs a second table, and its index jumps by one or two,
which is where off-by-one bugs live. A neater observation removes both.

## The key insight: a smaller symbol before a larger one is subtracted

In a valid numeral the values never go up from left to right, except inside the six pairs. And
every pair is exactly a symbol followed by a larger one. So the rule needs no list of pairs:

> **Key idea.** Compare each symbol with its right neighbour. If the neighbour is larger, subtract
> this symbol; otherwise add it.

`CM` becomes -100 + 1000 = 900, the same as the pair's value. Walking `"MCMLXXXIV"`, with the
total after each step:

```array
label: s
values: M C M L X X X I V
pointers: i=0
highlight: 0
caption: M (1000) >= C (100), so add: total 1000
---
label: s
values: M C M L X X X I V
pointers: i=1
highlight: 1
dim: 0
caption: C (100) < M (1000), so subtract: total 900
---
label: s
values: M C M L X X X I V
pointers: i=2
highlight: 2
dim: 0 1
caption: M (1000) >= L (50), so add: total 1900
---
label: s
values: M C M L X X X I V
pointers: i=7
highlight: 7
dim: 0..6
caption: L and the three X's were added (1980). I (1) < V (5): total 1979
---
label: s
values: M C M L X X X I V
pointers: i=8
highlight: 8
dim: 0..7
caption: V is last, nothing follows it, so add: total 1984
```

```mermaid
flowchart LR
  A["v = value of s[i]"] --> B{"next symbol exists<br/>and is larger?"}
  B -- yes --> S["total -= v"]:::warn
  B -- no --> P["total += v"]:::good
  S --> N["i += 1"]
  P --> N
  N --> A
```

This is a [running state in one pass](#/algo/learn/patterns/running-state-in-one-pass): one
total, one look at a neighbour, no backtracking. The symbol values sit in a
[hash map](#/algo/learn/data-structures/hash-maps-and-sets) (an array indexed by character, or a
`switch`, works just as well).

## The solution

```solution
```

**Why it's correct.** Split the numeral into its tokens. A single symbol that isn't the first half
of a pair is followed by a symbol no larger than itself (values don't increase outside pairs), or
by nothing, so it is added. In a pair, the first symbol is followed by a larger one and is
subtracted, and the second is followed by something smaller (a valid numeral never puts a larger
symbol right after a pair: `"IXX"` isn't allowed), so it is added. Every token contributes exactly
its value.

The bounds check `i + 1 < len(s)` must come first in the condition, so the last symbol never reads
past the end.

## Complexity

- **Time: O(n)**, one pass with O(1) work per symbol. Here n is at most 15.
- **Space: O(1)**: the table has seven entries whatever the input.

## Pitfalls and variations

- **Reading past the end.** Looking at `s[i + 1]` on the last symbol raises an `IndexError` in
  Python and reads out of bounds in C++.
- **Comparing with the previous symbol instead.** That works too, but needs a correction: add every
  symbol, and when a symbol is larger than the one before it, also subtract twice the previous one
  (it was added once by mistake and must also count negative). `"IX"`: 1, then 1 + 10 - 2 = 9.
- **Walking right to left** is the cleanest form of that: keep the largest value seen so far from
  the right, subtract any symbol smaller than it, and add the rest.
- **Validating the input** (a common follow-up). This code returns 99 for the invalid `"IC"` and 4
  for `"IIII"`. A short way to validate: convert the result back with
  [Integer to Roman](#/algo/problem/a66_integer_to_roman) and check that you get `s` again, since
  every number from 1 to 3999 has exactly one valid numeral.
- **Lowercase input or spaces:** ask, and normalize with `s.upper().strip()` if they're allowed.
