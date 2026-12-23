## Understand the problem

A string `x` divides `s` when `s` is `x` repeated a whole number of times. We want the longest `x`
that divides both strings, like the greatest common divisor of two numbers.

| `str1` | `str2` | Answer | Why |
|---|---|---|---|
| `"XYXYXY"` | `"XYXY"` | `"XY"` | three copies and two copies |
| `"HOPHOPHOPHOP"` | `"HOPHOP"` | `"HOPHOP"` | longer than the obvious `"HOP"` |
| `"ABAB"` | `"ABA"` | `""` | `"ABA"` only divides itself |
| `"ABCDEF"` | `"ABC"` | `""` | `"ABC"` is a prefix of `str1` but doesn't divide it |
| `"AAAAA"` | `"AAA"` | `"A"` | lengths 5 and 3 share only 1 |

Two facts narrow the search: a divisor of `s` is always a prefix of `s`, and its length divides
`len(s)`.

## Brute force: try each prefix, longest first

```python
for k in range(min(len(str1), len(str2)), 0, -1):
    if len(str1) % k == 0 and len(str2) % k == 0:
        block = str1[:k]
        if block * (len(str1) // k) == str1 and block * (len(str2) // k) == str2:
            return block
return ""
```

Each check builds and compares strings of length m + n, so the worst case is O(min(m, n) ·
(m + n)). Skipping lengths that don't divide both makes it much faster in practice, since few
lengths pass, but it still walks through every candidate length. With strings of at most 1,000
letters this runs in well under a millisecond, so the tests here can't tell it from the faster
idea below; the interviewer still wants the insight.

## The key insight: compare the two concatenations

If `x` divides both, `str1` is `x` repeated `a` times and `str2` is `x` repeated `b` times, so
`str1 + str2` and `str2 + str1` are both `x` repeated `a + b` times: they're equal. When the
concatenations differ, no common divisor exists:

```array
label: "ABAB"+"ABA"
values: A B A B A B A
---
label: "ABA"+"ABAB"
values: A B A A B A B
highlight: 3
caption: they first differ at index 3, so "ABAB" and "ABA" share no divisor
```

The converse holds too, and Euclid's algorithm shows it. For numbers, `gcd(a, b) = gcd(a - b, b)`
when `a >= b`. For strings that commute (`s1 + s2 == s2 + s1`), the shorter one `s2` is a prefix
of `s1`, so cut it off: what's left still commutes with `s2`, and has the same common divisors.
Repeat until one string is empty; the other is the answer, and its length is exactly
`gcd(len(str1), len(str2))`. On Example 1:

| `s1` | `s2` | Step | Lengths |
|---|---|---|---|
| `XYXYXY` | `XYXY` | cut `XYXY` off `s1` | gcd(6, 4) |
| `XY` | `XYXY` | cut `XY` off `s2` | gcd(2, 4) |
| `XY` | `XY` | cut `XY` off `s1` | gcd(2, 2) |
| `""` | `XY` | one is empty: the answer is `XY` | gcd(0, 2) = 2 |

So we don't have to run the string version at all: once the concatenations match, the answer is
the prefix of length `gcd(m, n)`.

```mermaid
flowchart LR
  A{"str1 + str2 ==<br/>str2 + str1?"} -- no --> E["return empty string"]:::bad
  A -- yes --> G["g = gcd(len(str1), len(str2))"]
  G --> R["return str1[:g]"]:::good
```

## The solution

```solution
```

The prefix of length `g` comes from `str1`, but `str2[:g]` is the same string: both strings are
repeats of it. `math.gcd` is Euclid's algorithm on the lengths; the Java version writes it out.

## Complexity

- **Time: O(m + n).** Building and comparing the two concatenations is linear, and gcd on the
  lengths takes O(log min(m, n)) steps.
- **Space: O(m + n)** for the two concatenations. Comparing them character by character with
  index arithmetic avoids building them, for O(1) extra space.

## Pitfalls and variations

- **Returning the shorter string, or the shortest repeating block.** In Example 2 the shortest
  block is `"HOP"`, but `"HOPHOP"` also divides both and is longer.
- **Taking `str1[:gcd]` without checking.** For `"ABCDEF"` and `"ABC"` the lengths give 3, but
  `"ABC"` doesn't divide `str1`. The concatenation check is what rules it out.
- **Checking only that one string starts with the other.** `"ABCABCD"` starts with `"ABC"`, yet
  they share no divisor.
- **The shortest repeating block of one string** (a common follow-up, "Repeated Substring
  Pattern"): `s` is a repeat of a shorter block exactly when `s` appears in `(s + s)[1:-1]`.
- **Many strings:** fold the pairwise answer, `gcdOfStrings(gcdOfStrings(a, b), c)`, stopping at
  the first `""`, as you would fold `gcd` over many numbers.
