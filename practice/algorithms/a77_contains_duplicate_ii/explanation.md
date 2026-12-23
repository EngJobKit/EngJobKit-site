## Understand the problem

This is [Contains Duplicate](#/algo/problem/a07_contains_duplicate) with a distance limit: two
copies of a value count only if their indices are at most `k` apart.

| `nums` | `k` | Answer | Why |
|---|---|---|---|
| `[4, 7, 2, 7]` | 2 | True | the 7s are 2 apart |
| `[5, 1, 8, 5]` | 2 | False | the 5s are 3 apart |
| `[5, 1, 8, 5]` | 3 | True | exactly `k` apart counts |
| `[1, 1]` | 0 | False | `k = 0` allows only `i == j`, which isn't two indices |
| `[1, 2, 3, 1]` | 100 | True | `k` can be larger than the array |
| `[2, 8, 3, 2, 1, 2]` | 2 | True | the *later* pair of 2s (indices 3 and 5) is close enough |

The last row is the one to remember: a value can appear many times, and only the nearest pair of
copies matters.

## Brute force: check the next k elements

For each index `i`, compare `nums[i]` with the values at `i + 1` through `i + k`:

```python
n = len(nums)
for i in range(n):
    for j in range(i + 1, min(i + k + 1, n)):
        if nums[i] == nums[j]:
            return True
return False
```

This is **O(n · min(n, k))**. With n and k both 10^5 and no nearby duplicate, that's about
5 billion comparisons. Slicing (`nums[i] in nums[i + 1 : i + k + 1]`) moves the inner loop into C,
but it's still O(n · k).

## The key insight: only the most recent copy matters

Walk the array left to right. When you reach index `j`, the earlier copy of `nums[j]` closest to
`j` is the most recent one. If that copy is more than `k` back, every older copy is even further.
So instead of looking back over `k` elements, remember one index per value: the last place it
appeared. That's a [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from value to
index:

```python
last_seen = {}
for i, x in enumerate(nums):
    if x in last_seen and i - last_seen[x] <= k:
        return True
    last_seen[x] = i  # overwrite: the newest copy is the only one that can still be close
return False
```

O(n) time, but the dict keeps an entry for every distinct value, even ones far behind.

## Better on memory: a sliding window of k values

Look at it from the other side: at index `i`, the only values that can pair with `nums[i]` are the
ones at indices `i - k` to `i - 1`. Keep exactly those values in a set, and slide it along: add
`nums[i]` after checking it, and drop `nums[i - k]`, which is about to fall out of range. This is a
[fixed-size sliding window](#/algo/learn/patterns/sliding-window).

Example 3, `nums = [2, 8, 3, 2, 1, 2]` with `k = 2` (the highlighted cells are the window when
`nums[i]` is checked):

```array
label: nums
values: 2 8 3 2 1 2
pointers: i=3
highlight: 1 2
dim: 0
caption: i = 3: the window {8, 3} has no 2; the 2 at index 0 has left it
---
label: nums
values: 2 8 3 2 1 2
pointers: i=4
highlight: 2 3
dim: 0 1
caption: i = 4: 2 came in and 8 left; the window {3, 2} has no 1
---
label: nums
values: 2 8 3 2 1 2
pointers: i=5
highlight: 3 4
dim: 0 1 2
caption: i = 5: 1 came in and 3 left; the window {2, 1} has a 2: True
```

Why a set and not a list? The window can hold up to 10^5 values, and `x in window` on a list
would scan them all: that's the brute force again.

## The solution

```solution
```

Why it works: when `nums[i]` is checked, the set holds exactly the values at indices
`max(0, i - k)` to `i - 1`, which are the only indices close enough to pair with `i`. So the check
finds a nearby copy exactly when one exists.

One detail makes the removal safe. A set holds each value once, so if the window had two copies
of a value, removing one would wrongly remove both. But two copies inside the window would be at
most `k` apart, and the loop would already have returned `True` when the second one arrived. So
the window's values are always distinct, and `remove(nums[i - k])` removes exactly the value at
index `i - k`.

With `k = 0`, each value is added and removed in the same step, so the window is always empty and
the answer is `False`, as it should be.

## Complexity

- **Time: O(n).** Each element is checked, added and removed once, each O(1) on average.
- **Space: O(min(n, k)).** The window holds at most `k` values. The dict version needs O(n) for
  the distinct values.

| Approach | Time | Extra space |
|---|---|---|
| Check the next k elements | O(n · min(n, k)) | O(1) |
| Sort (value, index) pairs, compare neighbours | O(n log n) | O(n) |
| Dict of last index | O(n) | O(n) |
| Sliding window set | O(n) | O(min(n, k)) |

Sorting works too: sort the pairs `(value, index)`, and equal values end up together with their
indices in order, so only neighbouring pairs need checking.

## Pitfalls and variations

- **Keeping the first index instead of the last.** `last_seen.setdefault(x, i)` never updates, so
  `[5, 1, 2, 3, 5, 4, 5]` with `k = 2` compares index 6 with index 0 and misses the pair at 4 and 6.
- **An off-by-one window.** The window must hold the previous `k` values, not `k + 1` or `k - 1`.
  Test with a pair exactly `k` apart (True) and exactly `k + 1` apart (False).
- **Checking after adding.** Adding `nums[i]` before the check finds `nums[i]` itself, and every
  answer is `True`.
- **`abs(i - j) <= k` versus `< k`.** Read the bound carefully: "at most k apart" includes `k`.
- **Values close, not equal** (Contains Duplicate III: `abs(nums[i] - nums[j]) <= t` as well): a
  set can't answer "is there a value within t of x?". Use buckets of width `t + 1`, keyed by
  `x // (t + 1)`: two values within `t` of each other land in the same bucket or in neighbouring
  ones, so each step checks three buckets. A sorted container (a balanced BST) also works, in
  O(n log k).
- **Return the pair, or the closest distance:** keep the dict of last indices, and record
  `i - last_seen[x]` whenever a value repeats.
- The same window move, with counts instead of a set, solves
  [Longest Substring Without Repeating Characters](#/algo/problem/a31_longest_substring_without_repeating_characters),
  where the window grows and shrinks instead of keeping a fixed size.
