## Understand the problem

One element has to go, and we want the longest run of 1s left afterwards. Look at that final run in
the original array: it was a stretch of `nums` that contained **at most one 0**, the element we
deleted, and it's one element shorter now. So:

> **answer = (longest window of `nums` with at most one zero) - 1**

The "- 1" holds even when the best window has no zero. If it's the whole array (all 1s), one of its
own elements must be deleted. If it isn't, there is a 0 next to it, and adding that 0 gives a
window one longer with one zero, which leads to the same answer.

| `nums` | Answer | Best window | Why |
|---|---|---|---|
| `[1, 1, 0, 1, 1, 1, 0, 1]` | 5 | indices 0..5 | delete the 0 at index 2 |
| `[1, 1, 1]` | 2 | the whole array | a 1 must be deleted |
| `[0, 0, 0]` | 0 | any single 0 | nothing but zeros |
| `[0, 1, 1]` | 2 | the whole array | delete the leading 0 |
| `[1, 0, 0, 1]` | 1 | `[1, 0]` | two zeros in a row can't both go |

Asking "must I delete one even if all are 1s?" is exactly the kind of question
[clarifying](#/algo/learn/approach/clarify-and-work-examples) is for. Here the answer is yes.

## Brute force

Try every deletion and measure the longest run of what's left:

```python
best = 0
for i in range(len(nums)):
    rest = nums[:i] + nums[i + 1 :]
    run = 0
    for x in rest:
        run = run + 1 if x == 1 else 0
        best = max(best, run)
```

`n` deletions, O(n) each: **O(n²)**. Deleting only zeros (and a single 1 if there are none) is
smarter but still O(n²) when half the array is zeros.

## The key insight: a window with at most one zero

The rephrasing turns this into the [sliding window](#/algo/learn/patterns/sliding-window) of
[Max Consecutive Ones III](#/algo/problem/a122_max_consecutive_ones_iii) with `k = 1`: the longest
window holding at most one zero, minus 1.

With only one zero allowed, the window doesn't need to shrink step by step. Keep `last_zero`, the
index of the most recent zero. When a new zero arrives, the window would hold two, and the one that
must leave is the old one, so `left` jumps straight to `last_zero + 1`. That's one number of
[running state](#/algo/learn/patterns/running-state-in-one-pass) instead of a count.

Example 1:

```array
label: nums
values: 1 1 0 1 1 1 0 1
pointers: left=0 right=5
highlight: 0..5
caption: one zero inside (index 2): length 6, so 5 after deleting it. Best 5
---
label: nums
values: 1 1 0 1 1 1 0 1
pointers: left=3 right=6
highlight: 3..6
dim: 0..2
caption: a zero arrives at 6: left jumps past the old zero, to 3. 4 - 1 = 3
---
label: nums
values: 1 1 0 1 1 1 0 1
pointers: left=3 right=7
highlight: 3..7
dim: 0..2
caption: length 5, so 4 after deleting index 6. The best stays 5
```

| `right` | Value | `last_zero` | `left` | `right - left` | Best |
|---|---|---|---|---|---|
| 0, 1 | 1, 1 | -1 | 0 | 0, 1 | 1 |
| 2 | 0 | 2 | 0 | 2 | 2 |
| 3, 4, 5 | 1, 1, 1 | 2 | 0 | 3, 4, 5 | 5 |
| 6 | 0 | 6 | 3 | 3 | 5 |
| 7 | 1 | 6 | 3 | 4 | 5 |

## The solution

```solution
```

`right - left` is the window's length minus 1, the run left after the deletion, so the loop records
the answer directly and there is no special case for an array of all 1s: the window covers
everything, and the answer is `n - 1`.

## Complexity

- **Time: O(n).** One pass, O(1) per element: `left` jumps instead of walking.
- **Space: O(1).** Two indices and the best length.

## Another way: the runs on either side of each zero

Deleting a 0 joins the run of 1s that ends just before it with the run that starts just after it.
So walk the array keeping two lengths: `cur`, the run of 1s ending at the current position, and
`prev`, the run that ended just before the most recent 0. At every position, `prev + cur` is the
run that deleting that 0 would give.

```python
prev = cur = best = 0
for x in nums:
    if x == 1:
        cur += 1
    else:
        prev, cur = cur, 0  # the run before this 0 is the left half of the next join
    best = max(best, prev + cur)
return min(best, len(nums) - 1)  # all 1s: one of them must still be deleted
```

On Example 1:

| `x` | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
|---|---|---|---|---|---|---|---|---|
| `prev` | 0 | 0 | 2 | 2 | 2 | 2 | 3 | 3 |
| `cur` | 1 | 2 | 0 | 1 | 2 | 3 | 0 | 1 |
| `prev + cur` | 1 | 2 | 2 | 3 | 4 | **5** | 3 | 4 |

Two zeros in a row work out by themselves: at the second one, `cur` is 0, so `prev` becomes 0 and
nothing joins across the pair. It's the same O(n) time and O(1) space as the window; the window
generalizes to `k` zeros more easily, and the run counts are easier to explain in one sentence.
Either is a complete answer.

## Pitfalls and variations

- **Forgetting the forced deletion.** All 1s gives `n - 1`, not `n`. A solution that only measures
  runs of 1s joined across a zero gets this wrong.
- **Two zeros in a row.** Only one can go, so `[1, 0, 0, 1]` gives 1. The window handles it: when
  the second zero arrives, `left` jumps past the first.
- **At most `k` deletions of zeros**, or `k` changes of 0 to 1: the general window with a zero
  count, as in [Max Consecutive Ones III](#/algo/problem/a122_max_consecutive_ones_iii). For a
  stream, keep the positions of the last `k` zeros in a queue and jump past the oldest.
- **Flip one 0 instead of deleting an element.** The same window, without the "- 1": a flipped 0
  stays in the run, and nothing has to go if there are no zeros.
- **Which element to delete.** Record `last_zero` whenever the best improves (any element will do
  when the array is all 1s).
