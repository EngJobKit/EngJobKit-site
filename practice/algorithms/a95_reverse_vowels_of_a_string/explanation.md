## Understand the problem

Only the vowels move. Think of the vowel positions as a row of slots: the vowels are read out in
order and written back into the same slots in reverse. Everything else, consonants, spaces,
digits and punctuation, stays exactly where it was.

| `s` | Answer | Why |
|---|---|---|
| `"education"` | `"odicatuen"` | vowels `e u a i o` become `o i a u e` |
| `"Rhythm"` | `"Rhythm"` | no vowels (`y` doesn't count) |
| `"Ice cream"` | `"ace creIm"` | the capital `I` moves with its case |
| `"bcadf"` | `"bcadf"` | a single vowel has nowhere to go |
| `"aA"` | `"Aa"` | upper and lower case are both vowels |

Clarify: are uppercase vowels included (yes), and is `y` a vowel (no)? Both change the answer.

## Brute force: collect, then refill

Two passes do it. The first collects the vowels in order; the second walks the string and replaces
each vowel with the last unused vowel from that list:

```python
vowels = [c for c in s if c in "aeiouAEIOU"]
return "".join(vowels.pop() if c in "aeiouAEIOU" else c for c in s)
```

That's **O(n)** time and O(n) extra space for the vowel list, which is already a fine answer. The
slow way to get it wrong is rebuilding the string for every swap, `s = s[:i] + s[j] + ...`:
each rebuild copies all n characters, so many swaps make it O(n²).

The tests here check correctness only: every one of these approaches is fast enough on 3 × 10^5
characters in practice (even the rebuild copies at C speed). The interviewer still expects the
one-pass two-pointer version below.

## The key insight: reverse with two pointers that skip non-vowels

Reversing an array swaps the outermost pair and works inward. Reversing only the vowels is the same
walk, except that each pointer skips characters that aren't vowels. When both stop, `lo` is on the
k-th vowel from the left and `hi` on the k-th vowel from the right, which is exactly the pair a
reversal exchanges. This is the
[pointers from both ends](#/algo/learn/patterns/two-pointers) pattern. On `"Ice cream"` (the `_` is
the space):

```array
label: chars
values: I c e _ c r e a m
pointers: lo=0 hi=8
highlight: 0
caption: I is a vowel but m isn't: move hi left
---
label: chars
values: I c e _ c r e a m
pointers: lo=0 hi=7
highlight: 0 7
caption: both on vowels: swap I and a, then move both inward
---
label: chars
values: a c e _ c r e I m
pointers: lo=2 hi=6
highlight: 2 6
caption: lo skipped c; e and e swap (no visible change)
---
label: chars
values: a c e _ c r e I m
pointers: lo=5 hi=5
dim: 3 4
caption: lo skipped the space and c; the pointers meet, so stop
```

The result is `"ace creIm"`. Each step moves at least one pointer inward, so the loop runs at most
n times.

## The solution

```solution
```

The `if / elif / else` moves one pointer per iteration while skipping, and both after a swap.
Writing it with inner `while` loops (`while lo < hi and chars[lo] not in VOWELS: lo += 1`) is
equally good; keep the `lo < hi` check inside those loops, or a string with no vowels runs off the
end. The set lookup is O(1); with only ten vowels, a string like `"aeiouAEIOU"` and `in` works too.

## Complexity

- **Time: O(n).** Each character is passed over by one pointer at most once, and the final join
  is one more pass.
- **Space: O(n)** for the list of characters, since Python and Java strings can't be changed in
  place. In C++, where the string is mutable, the swaps happen in place with O(1) extra space.

## Pitfalls and variations

- **Lowercase only.** `"aA"` must become `"Aa"`; a vowel set without capitals leaves it unchanged.
- **Swapping inside a Python string.** `s[lo] = ...` raises a `TypeError`: strings are immutable.
  Convert to a list first.
- **Missing the bounds check in skip loops**, which walks off the string when there are no vowels.
- **Changing the case of moved vowels.** The `I` in `"Ice cream"` stays a capital at its new spot.
- **Reverse only the letters** ("Reverse Only Letters"): the same walk with `str.isalpha` as the
  test. **Reverse each word** of a sentence: split on spaces and reverse each piece, or reverse the
  whole string and then each word, two-pointer style.
- **Is it a palindrome, ignoring non-letters?** The same pointers from both ends, comparing
  instead of swapping.
