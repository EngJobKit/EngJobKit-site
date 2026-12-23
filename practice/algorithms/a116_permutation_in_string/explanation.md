## Understand the problem

A permutation of `s1` is any rearrangement of its letters, so the question is: does `s2` have a
substring of length `len(s1)` with exactly the same letter counts as `s1`? Order inside the
substring doesn't matter, but the substring must be contiguous and must have no extra letters.

| `s1` | `s2` | Answer | Why |
|---|---|---|---|
| `"tea"` | `"seatbelt"` | `true` | `"eat"` at index 1 |
| `"noon"` | `"onion"` | `false` | the right letters, but never four in a row |
| `"stop"` | `"post"` | `true` | the whole of `s2` |
| `"ab"` | `"acb"` | `false` | `a` and `b` are there, but not next to each other |
| `"abcd"` | `"abc"` | `false` | `s2` is too short |

Write `m = len(s1)` and `n = len(s2)`. Edge cases worth saying out loud: `m > n` (the answer is
`false` without looking), repeated letters in `s1` (counts matter, not just which letters appear),
and a match at the very start or end of `s2`.

## Brute force

The tempting first idea, generating every permutation of `s1` and searching for each, costs m!
searches: 3.6 million for 10 letters, and about 10^18 for 20. Don't.

Better: there are only `n - m + 1` substrings of the right length. Count each one and compare with
`s1`'s counts:

```python
m = len(s1)
target = Counter(s1)
for i in range(len(s2) - m + 1):
    if Counter(s2[i : i + m]) == target:
        return True
return False
```

Each window costs O(m) to count, so this is **O((n - m + 1) · m)**. With `n = 100,000` and
`m = 50,000` that's 50,000 windows of 50,000 letters: 2.5 billion steps. Sorting each window
instead of counting it is worse, O(m log m) per window.

The waste: window `i + 1` shares all but two letters with window `i`, and we count those shared
letters again from nothing.

## The key insight: slide a fixed-size window

Moving the window one step to the right adds one letter, `s2[right]`, and removes one,
`s2[right - m]`. Keep the window's counts and apply just those two changes: O(1) per step. This is
the fixed-size version of the [sliding window](#/algo/learn/patterns/sliding-window).

That leaves the test: is the current window a permutation of `s1`? Comparing 26 counts at every
step is O(26) and already fine. But there is a neater O(1) test, the same running state that
[Minimum Window Substring](#/algo/problem/a30_minimum_window_substring) uses:

- `need[c]`: how many more `c`s the window needs to match `s1`. It starts as `s1`'s counts.
  Positive means still missing, zero means exactly enough, negative means the window has too
  many (a letter `s1` doesn't contain goes negative as soon as it enters).
- `missing`: the total of the positive `need` values, the number of `s1`'s letters the window
  still lacks. It starts at `m`.

When `missing == 0`, the window contains every letter of `s1` with its count. The window has
exactly `m` letters and `s1`'s letters already account for all `m` of them, so there is no room
for anything else: the window **is** a permutation of `s1`.

The window on `s1 = "tea"`, `s2 = "seatbelt"`:

```array
label: s2
values: s e a t b e l t
pointers: left=0 right=2
highlight: 0..2
caption: "sea": need[t] = 1, so missing = 1
---
label: s2
values: s e a t b e l t
pointers: left=1 right=3
highlight: 1..3
dim: 0
caption: t enters (missing 0); s leaves, a spare, so missing stays 0: found
```

Adding `c` always does `need[c] -= 1`, and lowers `missing` only if `c` was still needed
(`need[c] > 0` before the change). Removing `d` does `need[d] += 1`, and raises `missing` only if
the window is now short of `d` (`need[d] > 0` after the change). The `s` that left above had
`need[s] = -1`, a spare copy, so losing it cost nothing.

The trace for Example 2, `s1 = "noon"` (`need` starts at `n: 2, o: 2`, `missing = 4`):

| `right` | Enters | Leaves | Window | `need[n]` | `need[o]` | `missing` |
|---|---|---|---|---|---|---|
| 0 | `o` | | `o` | 2 | 1 | 3 |
| 1 | `n` | | `on` | 1 | 1 | 2 |
| 2 | `i` | | `oni` | 1 | 1 | 2 |
| 3 | `o` | | `onio` | 1 | 0 | 1 |
| 4 | `n` | `o` | `nion` | 0 | 1 | 1 |

`missing` never reaches 0: each window of four lacks one `n` or one `o`, so the answer is `false`.

## The solution

```solution
```

Why it works: every substring of length `m` is the window at exactly one step (`right` from
`m - 1` to `n - 1`), and at that step `missing == 0` exactly when the substring's counts equal
`s1`'s. While the window is still shorter than `m` (the first `m - 1` steps), it can't hold all `m`
of `s1`'s letters, so `missing` stays positive and no special case is needed.

What to watch for:

- **Add, then remove.** Adding `s2[right]` before removing `s2[right - m]` means the window briefly
  holds `m + 1` letters. That's fine: `missing` is checked only after the removal.
- **The early return for `m > n`** isn't needed for correctness (the loop would just never find a
  match) but it makes the intent obvious and skips building `need`.
- **Letters `s1` lacks** need no special case. Their `need` goes negative on entry and back toward
  0 on exit, and never touches `missing`.

## Complexity

- **Time: O(n + m).** Building `need` is O(m). Each letter of `s2` enters the window once and
  leaves once, and each change is O(1).
- **Space: O(1).** At most 26 counts. For an arbitrary alphabet it is O(k) for k distinct
  characters.

## Pitfalls and variations

- **Checking only which letters appear.** A set of `s1`'s letters accepts `"bba"` for `s1 = "aab"`.
  Count them.
- **Generating permutations.** O(m!) before any searching, and the interviewer will stop you.
- **Off-by-one on the window.** The letter leaving at step `right` is `s2[right - m]`, and only
  once `right >= m`. Removing `s2[right - m + 1]` keeps a window of `m - 1` letters.
- **Comparing two count arrays per step** (`window == target` over 26 entries) is a perfectly good
  answer: O(26n). Say that it's linear, then offer `missing` (or a `matches` count of letters whose
  counts agree) if asked to drop the factor of 26.
- **Return every match instead.** [Find All Anagrams in a String](#/algo/problem/a124_find_all_anagrams_in_a_string)
  is this loop with `result.append(right - m + 1)` in place of `return True`.
- **No fixed length.** When the window only has to *contain* `s1`'s letters, with extras allowed,
  the window grows and shrinks: [Minimum Window Substring](#/algo/problem/a30_minimum_window_substring).
- **Unicode or mixed case.** Use a hash map for `need` instead of 26 counts; nothing else changes.
