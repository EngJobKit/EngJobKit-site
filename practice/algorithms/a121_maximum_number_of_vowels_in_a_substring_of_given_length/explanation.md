## Understand the problem

Slide a window of exactly `k` letters over `s` and report the most vowels any position of the
window holds. Only `a`, `e`, `i`, `o` and `u` count.

| `s` | `k` | Answer | Why |
|---|---|---|---|
| `"beautifulday"` | 4 | 3 | `"beau"`, `"eaut"` or `"auti"` |
| `"rhythm"` | 2 | 0 | no vowels; `y` doesn't count |
| `"queueing"` | 5 | 5 | `"ueuei"` is all vowels |
| `"xyzae"` | 5 | 2 | `k = len(s)`: the whole string |

Edge cases: no vowels at all (answer 0), `k = 1` (1 if `s` has any vowel), `k = len(s)` (count the
whole string), and a best window at either end.

## Brute force

Count the vowels of each window from scratch:

```python
vowels = set("aeiou")
best = 0
for i in range(len(s) - k + 1):
    best = max(best, sum(c in vowels for c in s[i : i + k]))
```

`n - k + 1` windows of `k` letters: **O((n - k + 1) · k)**, around 2.5 billion letter checks for
`n = 100,000` and `k = 50,000`.

## The key insight: keep a running count

Neighboring windows share `k - 1` letters. Moving one step right brings in `s[right]` and drops
`s[right - k]`, so the vowel count changes by at most one in each direction. Keep the count and
adjust it for those two letters: the
[fixed-size sliding window](#/algo/learn/patterns/sliding-window), with one number of
[running state](#/algo/learn/patterns/running-state-in-one-pass).

Example 1, `k = 4`:

```array
label: s
values: b e a u t i f u l d a y
pointers: right=3
highlight: 0..3
caption: the first window "beau": 3 vowels. Best 3
---
label: s
values: b e a u t i f u l d a y
pointers: right=6
highlight: 3..6
dim: 0..2
caption: f enters (not a vowel), a leaves (a vowel): "utif", 2 vowels
---
label: s
values: b e a u t i f u l d a y
pointers: right=10
highlight: 7..10
dim: 0..6
caption: a enters, f leaves: "ulda", 2 vowels. The best stays 3
```

The whole run:

| `right` | Enters | Leaves | Count | Best |
|---|---|---|---|---|
| 0 to 3 | b, e, a, u | | 3 | 3 |
| 4 | t | b | 3 | 3 |
| 5 | i | e | 3 | 3 |
| 6 | f | a | 2 | 3 |
| 7 | u | u | 2 | 3 |
| 8 | l | t | 2 | 3 |
| 9 | d | i | 1 | 3 |
| 10 | a | f | 2 | 3 |
| 11 | y | u | 1 | 3 |

## The solution

```solution
```

Recording happens only once the window is full (`right >= k - 1`). Before that the count belongs to
a shorter prefix, which can't hold more vowels than the first full window anyway, so recording
early would do no harm here; it matters in variants where a partial window could look better.

The early return when the count reaches `k` is optional: no window can do better, so the rest of
the scan is wasted. On a string full of vowels it ends the loop after `k` letters.

To test it, run the cases that stress each line: `k = 1` (a letter leaves at every step after the
first), `k = len(s)` (one window, nothing ever leaves), a string with no vowels (the answer is 0),
and one full of vowels (the early return).

## Complexity

- **Time: O(n).** Each letter enters the window once and leaves once, with an O(1) set lookup
  each time.
- **Space: O(1).** A count and a five-letter set.

## Many questions about one string: prefix counts

A common follow-up: answer for many values of `k`, or count the vowels in many ranges `s[l..r]`.
Running the window again costs O(n) per question. Instead, build `prefix[i]`, the number of vowels
in `s[:i]`, once in O(n). Then any range `s[l..r]` holds `prefix[r + 1] - prefix[l]` vowels, an
O(1) answer ([prefix sums](#/algo/learn/patterns/prefix-sums-and-products)):

```python
prefix = [0]
for c in s:
    prefix.append(prefix[-1] + (c in "aeiou"))
# every window of length k, read from the same table
best = max(prefix[i + k] - prefix[i] for i in range(len(s) - k + 1))
```

For a single `k` this is also O(n), but it needs O(n) extra space, so the running count is the
better answer. The table pays off once several questions are asked about the same string.

## Pitfalls and variations

- **Counting `y`.** Read the statement: here it isn't a vowel. Ask if the interviewer doesn't say.
- **The leaving letter's index.** When `s[right]` enters, `s[right - k]` leaves, and only once
  `right >= k`.
- **Recomputing the count per window**, even with a fast built-in such as `str.count`, is still
  O(n·k). The point of the window is that each letter is looked at twice in total.
- **Uppercase or other alphabets.** Put the vowels in a set (`"aeiouAEIOU"`) and nothing else
  changes.
- **Other fixed windows.** [Maximum Average Subarray I](#/algo/problem/a120_maximum_average_subarray_i)
  keeps a running sum instead of a count, and [Permutation in String](#/algo/problem/a116_permutation_in_string)
  keeps a count for every letter.
- **"Take `k` cards from either end of a row."** The cards you leave form a window of `n - k`, so
  minimizing what's left is a fixed-size window over the middle.
- **Window of variable size.** "The longest substring with at most `k` consonants" can't use a fixed
  window: grow it, and shrink it when it holds too many, as in
  [Max Consecutive Ones III](#/algo/problem/a122_max_consecutive_ones_iii).
