## Understand the problem

Pick `k` indices; the score is (sum of their `nums1` values) × (smallest of their `nums2` values).
The two factors pull in different directions: the sum wants the largest `nums1` values, but each
chosen index can drag the minimum down. Example 3 shows the conflict: the three largest `nums1`
values score 17, while giving up the 6 (whose `nums2` is 1) scores 22.

| `nums1` | `nums2` | `k` | Answer | Why |
|---|---|---|---|---|
| `[5, 5, 5]` | `[2, 7, 3]` | 1 | 35 | one index: the best `nums1[i] * nums2[i]` |
| `[1, 2, 3]` | `[4, 5, 6]` | 3 | 24 | `k = n`: no choice, `6 * 4` |
| `[1, 1, 10]` | `[10, 10, 9]` | 2 | 99 | the 9 costs a little minimum and adds a lot of sum |
| `[4, 7]` | `[0, 9]` | 2 | 0 | a `nums2` of 0 makes the score 0 |
| `[10^5] * 3` | `[10^5] * 3` | 3 | 3 × 10^10 | over 2^31: use 64 bits in Java and C++ |

## Brute force

Try every set of `k` indices: C(n, k) sets, exponential when `k` is near n/2.

A big improvement is to **fix the minimum**. Suppose index `i` supplies the smallest `nums2` value.
Then the other `k - 1` indices must have `nums2[j] >= nums2[i]`, and the best choice among them is
simply the `k - 1` largest `nums1` values. Trying every `i`:

```python
def max_score(nums1, nums2, k):
    best = 0
    for i in range(len(nums1)):
        others = sorted(
            (nums1[j] for j in range(len(nums1)) if j != i and nums2[j] >= nums2[i]),
            reverse=True,
        )
        if len(others) >= k - 1:
            best = max(best, (nums1[i] + sum(others[: k - 1])) * nums2[i])
    return best
```

That is **O(n² log n)**: about 10^10 operations for n = 10^5. The large tests reject it. But it
contains the idea: for each candidate minimum, take the largest `nums1` values among the indices
allowed with it.

## The key insight: sort by nums2, keep the best k in a heap

Sort the indices by `nums2` from **largest to smallest** and walk down that order. At step `i`:

- the current `nums2` value is the smallest seen so far, so it is the minimum of any set chosen
  from the indices seen so far;
- the indices allowed with it are exactly the ones seen so far, a set that only grows.

So we need "the `k` largest `nums1` values of a growing set", which is the
[top-k pattern](#/algo/learn/patterns/heaps-and-top-k): a **min**-heap of size `k`, with a
running sum. Push each new `nums1` value and add it to the sum; if the heap holds `k + 1` values,
pop the smallest and subtract it. Whenever the heap holds exactly `k` values, the candidate score
is `sum * current nums2`.

Example 1 sorted by `nums2`, largest first. Each cell is `(nums1, nums2)`; highlighted cells are in
the heap, dimmed ones were popped:

```array
label: sorted
values: (1,5) (3,4) (2,3) (4,1)
pointers: i=0
highlight: 0
caption: heap {1}: fewer than k = 2 values, no score yet
---
label: sorted
values: (1,5) (3,4) (2,3) (4,1)
pointers: i=1
highlight: 0 1
caption: heap {1, 3}: sum 4, current nums2 4. Score 16
---
label: sorted
values: (1,5) (3,4) (2,3) (4,1)
pointers: i=2
highlight: 1 2
dim: 0
caption: push 2, pop 1: heap {2, 3}, sum 5 × 3 = 15
---
label: sorted
values: (1,5) (3,4) (2,3) (4,1)
pointers: i=3
highlight: 1 3
dim: 0 2
caption: push 4, pop 2: heap {3, 4}, sum 7 × 1 = 7. Best: 16
```

```mermaid
flowchart TD
  A["sort pairs by nums2, largest first"] --> B["next pair (x, m)"]
  B --> C["push x, sum += x"]
  C --> D{"heap holds k + 1?"}
  D -->|yes| E["sum -= pop smallest"]
  D -->|no| F{"heap holds k?"}
  E --> F
  F -->|yes| G["best = max(best, sum × m)"]:::accent
  F -->|no| B
  G --> B
```

## The solution

```solution
```

Why it works, in two halves. First, no candidate is too big: the heap's indices all have
`nums2` at least the current value, so their real score is at least `sum * current nums2`. Second,
some candidate reaches the answer: take the best set, and stop the walk at the last of its indices
in sorted order. Every index of the set has been seen, the current `nums2` value is the set's
minimum `m`, and the heap holds the `k` largest `nums1` values seen so far, whose sum is at least
the set's sum. So that candidate is at least the answer, and the largest candidate is exactly the
answer.

One case looks wrong but isn't. When the value just pushed is itself the smallest and gets popped
straight away, the heap holds `k` indices that don't include the current one, yet the candidate
multiplies by the current `nums2`. That is the first half above at work: those `k` indices all
have `nums2` at least the current value, so the candidate *underestimates* their real score, which
can never produce a wrong maximum. (Their real score was already counted at an earlier step.)

Things to watch:

- **Largest `nums2` first.** Ascending order makes the current value the largest seen, which is
  never the minimum of the set.
- **Score only with exactly `k` values.** Fewer means the set is too small.
- **The running sum.** Summing the heap at every step would cost O(k) each time and bring back
  O(n·k).
- **64-bit arithmetic.** The sum reaches 10^10 and the product 10^15. Python's integers don't
  overflow; in Java and C++ keep `sum` and `best` in `long`, and multiply as `long`.

## Complexity

- **Time: O(n log n).** Sorting is O(n log n); each index is pushed once and popped at most once,
  O(log k) each.
- **Space: O(n)** for the sorted pairs, plus O(k) for the heap.

## Pitfalls and variations

- **Greedy on `nums1` alone or on `nums1[i] * nums2[i]`** fails, as Example 3 shows.
- **Forgetting that `heapq` is a min-heap** is not a problem here: we want to evict the smallest
  `nums1`, which is exactly what a min-heap does. Using a max-heap would evict the wrong end.
- **Maximum Performance of a Team** is this problem with "at most `k`" instead of "exactly `k`",
  and speed and efficiency for `nums1` and `nums2`: score every prefix, even with fewer than `k`
  in the heap. The answer there is taken modulo 10^9 + 7, but only after maximizing on the exact
  values.
- **Minimum Cost to Hire K Workers** sorts by wage-to-quality ratio and keeps the `k` smallest
  qualities in a max-heap: the same sweep with the polarity flipped.
- **The pattern:** when a score combines a sum over a set with a min or max over the same set,
  sort by the min/max key so it is fixed at each step, and keep the best set for the other key in a
  heap. [IPO](#/algo/problem/a200_ipo) sorts by one key and heaps the other in the same way.
