## Understand the problem

Two rules turn `s` into the string we actually test: letters are compared without case, and
anything that isn't a letter or a digit is ignored. Then it's an ordinary palindrome check.

| `s` | What counts | Answer | Why |
|---|---|---|---|
| `"Was it a car, or a cat, I saw?"` | `wasitacaroracatisaw` | True | same backwards |
| `"Top 10 pot"` | `top10pot` | False | digits count: `1` and `0` don't match |
| `"RaceCar"` | `racecar` | True | case doesn't matter |
| `"?! "` | nothing | True | the empty string is a palindrome |
| `"ab_a"` | `aba` | True | `_` is not a letter or digit |
| `"0P"` | `0p` | False | a digit is never equal to a letter |

Things to ask before coding: do digits count (yes), does case matter (no), and what about an
input with no letters at all (it is a palindrome). The last two rows are the classic traps: a
regex like `\W` keeps the underscore, and a case-insensitive comparison done by hand with
character codes can match `0` with `P`, because they are 32 codes apart, exactly like `p` and `P`.

## Brute force: clean, then compare with the reverse

Build the string that counts, then compare it with itself reversed:

```python
kept = [c.lower() for c in s if c.isalnum()]
return kept == kept[::-1]
```

This is already **O(n) time**, and it's a fine first answer to say out loud. Its cost is the
**O(n) extra space** for `kept` and for its reversed copy. The tests can't tell the two apart (both
are linear), so this passes them, but the interviewer's follow-up is always the same: do it without
the copy.

One version really is slow: checking the ends and recursing on `s[1:-1]`. Each slice copies the
rest of the string, so it costs O(n²) time, and the recursion is n/2 calls deep.

## The key insight: walk in from both ends, skipping what doesn't count

The reversed-copy check compares the first kept character with the last, the second with the
second to last, and so on. Two [pointers from both ends](#/algo/learn/patterns/two-pointers) make
exactly those comparisons on `s` itself. Each step does one of three things:

- `s[lo]` doesn't count: move `lo` right, compare nothing.
- `s[hi]` doesn't count: move `hi` left, compare nothing.
- both count: compare them ignoring case. A mismatch means `False`; a match moves both inwards.

When the pointers meet, every pair has matched. A single character left in the middle needs no
partner. Here is `"Ah, ha!"`:

```array
label: s
values: A h , " " h a !
pointers: lo=0 hi=6
caption: "!" doesn't count: hi moves left without comparing
---
label: s
values: A h , " " h a !
pointers: lo=0 hi=5
highlight: 0 5
dim: 6
caption: "A" and "a" match ignoring case: both move in
---
label: s
values: A h , " " h a !
pointers: lo=1 hi=4
highlight: 1 4
dim: 0 5 6
caption: "h" and "h" match: both move in
---
label: s
values: A h , " " h a !
pointers: lo=3 hi=3
dim: 0 1 2 4 5 6
caption: lo skips the comma and reaches hi: every pair matched, True
```

And Example 2, where the walk finds the mismatch in the middle:

```array
label: s
values: T o p " " 1 0 " " p o t
pointers: lo=3 hi=6
dim: 0 1 2 7 8 9
caption: three pairs matched. Both pointers are on spaces, which are skipped
---
label: s
values: T o p " " 1 0 " " p o t
pointers: lo=4 hi=5
highlight: 4 5
dim: 0 1 2 3 6 7 8 9
caption: "1" and "0" differ: return False
```

The pointers visit the characters the cleaned string would hold, in the same order, so they make
the same comparisons. They just never write the cleaned string down.

## The solution

```solution
```

Each pass through the loop does one thing: skip on the left, skip on the right, or compare. That
is easier to get right than inner `while` loops that skip runs of punctuation, which each need
their own `lo < hi` check (without it, `"!!!"` walks off the end of the string).

`lower()` is applied to one character at a time, so no lower-cased copy of the whole string is made.
`s.lower()` at the start would be simpler, and it is O(n) extra space again.

## Complexity

- **Time: O(n).** Every pass moves `lo` right, `hi` left, or both, and they stop when they meet, so
  there are at most n - 1 passes, each O(1).
- **Space: O(1).** Two indices. The brute force used O(n) for the cleaned copy and its reverse.

## Pitfalls and variations

- **`isalpha()` instead of `isalnum()`.** Digits count: `"0P"` keeps `0p`, which is not a palindrome,
  but with letters only it becomes `p`, which is.
- **Hand-made case folding.** Comparing character codes and allowing a difference of 32 matches
  `0` with `P` and `1` with `Q`. Lower-case both characters with the library instead.
- **`\w` or `\W` in a regex.** Both treat `_` as a word character, so `"ab_a"` is judged
  `"ab_a"`, not `"aba"`. The character class `[^a-zA-Z0-9]` is what's meant.
- **C++ `isalnum` and `tolower` on a plain `char`.** They take an `int` that must fit in an
  `unsigned char`, so a negative `char` (non-ASCII input) is undefined behavior. Convert to
  `unsigned char` first.
- **Unicode.** Python's `isalnum()` also accepts letters like `é` and digits from other scripts.
  For real text you'd ask whether `é` equals `e`, and use `casefold()` and normalization.
- **Valid Palindrome II: delete at most one character.** Walk the same way. At the first mismatch,
  the answer is whether `s[lo + 1 .. hi]` or `s[lo .. hi - 1]` is a plain palindrome: two more O(n)
  walks, still O(n) in total.
- **The longest palindrome inside a string** runs the pointers the other way, outwards from each
  center: [Longest Palindromic Substring](#/algo/problem/a26_longest_palindromic_substring).
- **A palindrome linked list** has no `hi` pointer to walk backwards. Find the middle with fast and
  slow pointers, reverse the second half, then compare the halves, as in
  [Reorder List](#/algo/problem/a40_reorder_list).
