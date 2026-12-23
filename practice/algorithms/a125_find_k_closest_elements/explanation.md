## Understand the problem

We pick the `k` elements nearest to `x`, with ties going to the smaller value, and return them in
ascending order. `x` need not be in `arr`, or even inside its range.

The fact that makes this easy: **the answer is a contiguous block of `arr`**, a window of length
`k`. An element that sits between two chosen elements in sorted order lies between them in value
too, so it's no farther from `x` than the farther of the two: it would be chosen first. And since
the window is a piece of a sorted array, it's already in ascending order.

| `arr` | `k` | `x` | Answer | Note |
|---|---|---|---|---|
| `[1, 3, 5, 8, 9, 12]` | 3 | 7 | `[5, 8, 9]` | 5 and 9 tie at distance 2; both fit |
| `[2, 4, 6, 8]` | 2 | 20 | `[6, 8]` | `x` above everything: the last `k` |
| `[10, 20, 30, 40]` | 1 | 25 | `[20]` | a tie goes to the smaller value |
| `[5, 6, 7, 8]` | 2 | -3 | `[5, 6]` | `x` below everything: the first `k` |
| `[1, 1, 2, 2, 2, 2, 2, 3, 3]` | 3 | 3 | `[2, 3, 3]` | duplicates (see the pitfalls) |

## Brute force

Sort by distance, breaking ties by value, take `k`, and sort those back into order:

```python
closest = sorted(arr, key=lambda a: (abs(a - x), a))[:k]
return sorted(closest)
```

That's **O(n log n)**. A max-heap of size `k` makes it O(n log k)
([top k with a heap](#/algo/learn/patterns/heaps-and-top-k)), but both ignore that `arr` is
already sorted.

## Better: shrink the window from both ends

Start with the whole array as the window and drop the end that is farther from `x` until `k`
elements remain. On a tie drop the right end, since ties go to the smaller value. This is
[two pointers from both ends](#/algo/learn/patterns/two-pointers):

```python
lo, hi = 0, len(arr) - 1
while hi - lo + 1 > k:
    if x - arr[lo] > arr[hi] - x:
        lo += 1  # the left end is strictly farther
    else:
        hi -= 1  # the right end is farther, or tied and larger
return arr[lo : hi + 1]
```

**O(n - k)** time: a good answer, and linear. But the window's left edge can be found without
walking.

## The key insight: binary search for the left edge

The window starts at some `i` between 0 and `n - k`. Compare the window starting at `i` with the
one starting at `i + 1`. They share everything except `arr[i]` (only in the first) and `arr[i + k]`
(only in the second). So:

- If `x - arr[i] > arr[i + k] - x`, then `arr[i + k]` is strictly closer than `arr[i]`, and the
  answer starts **after** `i`.
- Otherwise `arr[i]` is at least as close (and wins ties, being smaller), and the answer starts
  **at `i` or before**.

The test is the same as `arr[i] + arr[i + k] < 2x`, and the left side only grows as `i` grows. So
it is true for a run of starts and then false for the rest: a monotonic yes-or-no question, which
is exactly what [binary search](#/algo/learn/patterns/binary-search) needs. Search for the first
start where it's false.

Example 1, with `lo` and `hi` bounding the start of the window (0 to `n - k = 3`):

```array
label: arr
values: 1 3 5 8 9 12
pointers: lo=0 mid=1 hi=3
highlight: 1 4
caption: arr[1] = 3 vs arr[4] = 9: 7 - 3 = 4 > 9 - 7 = 2, so lo = 2
---
label: arr
values: 1 3 5 8 9 12
pointers: lo=2 mid=2 hi=3
highlight: 2 5
dim: 0 1
caption: arr[2] = 5 vs arr[5] = 12: 7 - 5 = 2 is not > 5, so hi = 2
---
label: arr
values: 1 3 5 8 9 12
pointers: lo=2 hi=2
highlight: 2..4
dim: 0 1 5
caption: lo == hi: the window starts at 2. Answer [5, 8, 9]
```

```mermaid
flowchart TD
  A["lo = 0, hi = n - k"] --> B{"lo < hi?"}
  B -- no --> R["return arr[lo : lo + k]"]:::good
  B -- yes --> M["mid = (lo + hi) // 2"]
  M --> C{"x - arr[mid] > arr[mid + k] - x?"}
  C -- "yes: arr[mid + k] is closer" --> L["lo = mid + 1"] --> B
  C -- "no: arr[mid] is as close" --> H["hi = mid"] --> B
```

## The solution

```solution
```

**Why the signed differences matter.** The test compares `x - arr[mid]` with `arr[mid + k] - x`,
not their absolute values. When both elements are on the same side of `x`, the signed values still
say which window is better, and absolute values don't. Take `arr = [1, 1, 2, 2, 2, 2, 2, 3, 3]`,
`k = 3`, `x = 3`. At `mid = 3`, `|3 - 2|` and `|2 - 3|` are both 1, so an absolute-value test moves
`hi` left, and ends with `[2, 2, 2]`. The signed test sees `1 > -1` and moves right, to the correct
`[2, 3, 3]`.

**Why `hi = n - k`.** The window must fit: a start past `n - k` would run off the end, and
`arr[mid + k]` is only defined for `mid < n - k`, which `lo < hi <= n - k` guarantees.

## Complexity

- **Time: O(log(n - k) + k).** The binary search halves `n - k + 1` candidate starts; copying the
  answer costs O(k).
- **Space: O(1)** besides the `k`-element answer.

A note on the tests: with `n` at most 10,000, a sort, a heap or the two-pointer walk all finish in
a few milliseconds, so no time limit could tell them apart from the binary search. The tests check
correctness only. In an interview, though, the follow-up is there for a reason: say that the
answer is a window, mention the O(n - k) shrink, then give the O(log n + k) search.

## Pitfalls and variations

- **Absolute values in the test**, shown above: they break on duplicates.
- **`>` versus `>=`.** On a tie, the left element wins, so move right only when the right element
  is *strictly* closer. With `>=`, Example 3 returns `[30]`.
- **Searching for `x` first** (binary search for where `x` would go, then grow a window outward
  with two pointers) is also O(log n + k) and is a fine answer. Be careful at the array's ends and
  with ties.
- **Forgetting to sort the heap's output.** A heap gives the `k` closest in no particular order.
- **The single closest element** (`k = 1`): find where `x` would be inserted and compare the
  neighbors on either side.
- **Unsorted input**, such as the `k` closest points to the origin: there's no window, so use a
  size-`k` heap or quickselect, as in [Top K Frequent Elements](#/algo/problem/a14_top_k_frequent_elements).
- **The `k` values closest to `x` in a binary search tree**: an in-order traversal yields a sorted
  sequence, and the same window logic applies to it.
