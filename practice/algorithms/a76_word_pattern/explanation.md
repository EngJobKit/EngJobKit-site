## Understand the problem

Split `s` into words. The i-th letter of the pattern pairs with the i-th word, and the pairing must
be a one-to-one correspondence:

1. **Consistent:** every copy of a letter pairs with the same word.
2. **One-to-one:** two different letters never pair with the same word.

| `pattern` | `s` | Answer | Why |
|---|---|---|---|
| `"abba"` | `"red blue blue red"` | True | a = red, b = blue |
| `"abc"` | `"up up down"` | False | a and b would share "up" (rule 2) |
| `"aaa"` | `"go go stop"` | False | a would be both "go" and "stop" (rule 1) |
| `"ab"` | `"hi there friend"` | False | 2 letters, 3 words |
| `"ab"` | `"cat cats"` | True | "cat" and "cats" are different words |
| `"abcd"` | `"d c b a"` | True | the words' spelling doesn't matter, only which are equal |

Things to clarify: can `s` have several spaces in a row, or leading spaces? (Not here.) Is the
comparison case-sensitive? (Yes, but everything is lowercase.)

## Brute force: compare every pair of positions

After splitting, the pattern and the words must have the same shape: for every pair of positions
`i < j`, the letters are equal exactly when the words are equal.

```python
words = s.split(" ")
if len(words) != len(pattern):
    return False
n = len(words)
for i in range(n):
    for j in range(i + 1, n):
        if (pattern[i] == pattern[j]) != (words[i] == words[j]):
            return False
return True
```

That's **O(n²)** pairs for n words, each pair comparing two strings: 50 million pairs for 10^4
words. Every pair asks the same thing about the past: what did this letter, or this word, pair with
before?

## The key insight: remember each partner, both ways

Walk the pairs once and record them in two
[hash maps](#/algo/learn/data-structures/hash-maps-and-sets): letter to word, and word to letter.
The first enforces rule 1, the second rule 2. Each pair must agree with both:

```grid
rowlabels: pattern s
a b b a
red blue blue red
highlight: 0,0 1,0
caption: a and "red" are both new: record a = red both ways
---
rowlabels: pattern s
a b b a
red blue blue red
dim: 0,0 1,0
highlight: 0,1 1,1
caption: b and "blue" are both new: record b = blue both ways
---
rowlabels: pattern s
a b b a
red blue blue red
dim: 0,0 1,0
highlight: 0,2 1,2 0,3 1,3
caption: b = blue and a = red agree with both dicts: return True
```

Why both? Example 2 passes the letter-to-word check: a pairs with "up" and b pairs with "up", and
neither letter ever changes its word. Only the word-to-letter dict sees that "up" already belongs
to a when b claims it:

```mermaid
flowchart LR
  a(("#nbsp;a#nbsp;")) --> up["up"]:::bad
  b(("#nbsp;b#nbsp;")) --> up
  c(("#nbsp;c#nbsp;")) --> down["down"]
```

This is exactly the check from [Isomorphic Strings](#/algo/problem/a75_isomorphic_strings), with
a list of words in place of the second string.

## The solution

```solution
```

Why it works: a pairing that agrees with the letter-to-word dict at every position gives each
letter one word; one that agrees with the word-to-letter dict gives each word one letter. Together
that's a one-to-one correspondence, which is the definition of following the pattern. The length
check comes first because `zip` would otherwise stop quietly at the shorter of the two, and
`"ab"` would seem to match `"hi there friend"`.

## Complexity

Write n for the number of letters and L for the length of `s`.

- **Time: O(n + L).** Splitting reads `s` once. Hashing or comparing a word costs O(its length),
  so all the dict work together is O(L).
- **Space: O(L).** The list of words holds all of `s`. The dicts hold at most 26 entries each,
  because there are only 26 letters (and only 26 distinct words can be paired with them).

| Approach | Time | Extra space |
|---|---|---|
| Compare every pair of positions | O(n² · word length) | O(L) for the words |
| Two dicts | O(n + L) | O(L) |

## Pitfalls and variations

- **Forgetting the length check.** `zip` stops at the shorter sequence, so `"ab"` against three
  words, or `"aaa"` against `"go go"`, slips through. (`zip(..., strict=True)` would raise instead.)
- **Only one dict.** It accepts `"abc"` and `"up up down"`. Test with two letters on one word.
- **Comparing distinct counts alone.** `len(set(pattern)) == len(set(words))` is necessary but
  not enough: `"aab"` and `"x y y"` both have two distinct items. Adding the number of distinct
  pairs fixes it: `len(set(pattern)) == len(set(zip(pattern, words))) == len(set(words))`.
- **Splitting by hand.** `s.split(" ")` and `s.split()` agree here, because the words are separated
  by single spaces. With messy spacing `split(" ")` makes empty words; `split()` doesn't.
- **The `index` one-liner.** `[pattern.index(c) for c in pattern] == [words.index(w) for w in words]`
  compares shapes, but `list.index` scans from the front every time: O(n²) in the worst case.
- **No spaces at all** (Word Pattern II: does `"abab"` match `"redblueredblue"`?): you no longer
  know where words end. Try every split with
  [backtracking](#/algo/learn/patterns/backtracking), keeping the same two dicts, and undo a
  pairing when you back out of it.
- **Many strings against one pattern** (which words of a list follow `"abb"`?): compute each word's
  shape once and compare shapes, or group words by shape as a dict key. See
  [hashing](#/algo/learn/patterns/hashing).
