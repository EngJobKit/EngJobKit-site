## Understand the problem

An anagram of `p` is any rearrangement of its letters. So we want every start `i` where the
substring of `s` of length `m = len(p)` starting at `i` has exactly `p`'s letter counts. With
`n = len(s)` there are `n - m + 1` candidate starts.

| `s` | `p` | Answer | Note |
|---|---|---|---|
| `"torrotor"` | `"rot"` | `[0, 3, 5]` | |
| `"aaaa"` | `"aa"` | `[0, 1, 2]` | anagrams can overlap |
| `"abc"` | `"abcd"` | `[]` | `p` is longer than `s` |
| `"abab"` | `"ab"` | `[0, 1, 2]` | `"ba"` counts too |
| `"aab"` | `"ab"` | `[1]` | `"aa"` has the right length but the wrong counts |

Edge cases: `m > n` (no answers), overlapping answers, answers at both ends of `s`, and repeated
letters in `p`.

## Brute force

Count every window and compare with `p`'s counts:

```python
target = Counter(p)
result = []
for i in range(len(s) - m + 1):
    if Counter(s[i : i + m]) == target:
        result.append(i)
```

Each comparison counts `m` letters, so this is **O((n - m + 1) · m)**: with `n = 100,000` and
`m = 50,000`, about 2.5 billion letter counts. Sorting each window instead is worse,
O(m log m) per window.

## The key insight: slide the window, and count what's off

Windows `i` and `i + 1` share `m - 1` letters: one letter enters on the right, one leaves on the
left. Update the counts for just those two and each step costs O(1) instead of O(m). That's the
[fixed-size sliding window](#/algo/learn/patterns/sliding-window).

Testing a window by comparing 26 counts is O(26) per step, which is already linear overall. To
make the test O(1), track how far the window is from `p` with one table and one number:

- `diff[c]`: the window's count of `c` minus `p`'s count of `c`. It starts at minus `p`'s counts
  (an empty window lacks everything).
- `off`: how many letters have `diff[c] != 0`. It starts at the number of distinct letters in `p`.

The window is an anagram exactly when `off == 0`. When a letter enters, its `diff` goes up by 1;
when one leaves, its `diff` goes down by 1. Either way, `off` can change only if that letter's
`diff` **was 0** (it's about to become unbalanced: `off += 1`) or **becomes 0** (it's balanced
now: `off -= 1`).

The window on `s = "torrotor"`, `p = "rot"`:

```array
label: s
values: t o r r o t o r
pointers: right=2
highlight: 0..2
caption: "tor": every diff is 0, off = 0. Record 0
---
label: s
values: t o r r o t o r
pointers: right=4
highlight: 2..4
dim: 0 1
caption: "rro": diff[r] = +1, diff[t] = -1, so off = 2
---
label: s
values: t o r r o t o r
pointers: right=5
highlight: 3..5
dim: 0..2
caption: t enters (diff[t] back to 0), r leaves (diff[r] back to 0): record 3
```

The full trace (`p` gives `diff` = `t: -1, o: -1, r: -1` and `off = 3` to start):

| `right` | Enters | Leaves | Window | `diff` t, o, r | `off` | Record |
|---|---|---|---|---|---|---|
| 0 | t | | `t` | 0, -1, -1 | 2 | |
| 1 | o | | `to` | 0, 0, -1 | 1 | |
| 2 | r | | `tor` | 0, 0, 0 | 0 | 0 |
| 3 | r | t | `orr` | -1, 0, +1 | 2 | |
| 4 | o | o | `rro` | -1, 0, +1 | 2 | |
| 5 | t | r | `rot` | 0, 0, 0 | 0 | 3 |
| 6 | o | r | `oto` | 0, +1, -1 | 2 | |
| 7 | r | o | `tor` | 0, 0, 0 | 0 | 5 |

At `right = 4` the same letter enters and leaves: `off` goes up and back down, and nothing changes.

## The solution

```solution
```

Why it works: each window of length `m` is the window at exactly one step, and `off == 0` means
every letter's count matches `p`'s. That also forces the window to have exactly `m` letters, so
the record needs no separate length check: while the window is still shorter than `m`, some letter
is missing and `off` is positive.

What to watch for:

- **Enter before leave, or the other way round**: either order works, as long as both happen before
  testing `off`.
- **The leaving letter** is `s[right - m]`, and only once `right >= m`.
- **The start of the window** is `right - m + 1`, not `right`.

## Complexity

- **Time: O(n + m).** O(m) to set up `diff` from `p`, then O(1) per letter of `s`.
- **Space: O(1)** for the counts (26 letters, or O(k) for an alphabet of k characters), plus the
  output.

## Pitfalls and variations

- **A set instead of counts.** `"abb"` and `"aab"` have the same set of letters but aren't
  anagrams. Count.
- **Generating the permutations of `p`.** O(m!) before searching anything.
- **Answers in increasing order.** The window produces them left to right, so they come out sorted
  for free, which matters if the interviewer asks for that.
- **Just "is there one?"** [Permutation in String](#/algo/problem/a116_permutation_in_string) is
  this loop with an early `return True`. It tracks the same thing a different way: how many of
  `p`'s letters the window still lacks.
- **Whole words instead of letters.**
  [Substring with Concatenation of All Words](#/algo/problem/a119_substring_with_concatenation_of_all_words)
  runs this window over the words of `s`, once for each offset.
- **A window that only has to contain `p`'s letters, extras allowed**: the window can't be a fixed
  size any more; see [Minimum Window Substring](#/algo/problem/a30_minimum_window_substring).
- **Grouping words that are anagrams of each other** is a hashing problem rather than a window:
  [Group Anagrams](#/algo/problem/a29_group_anagrams).
