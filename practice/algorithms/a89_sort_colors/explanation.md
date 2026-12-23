## Understand the problem

This is sorting a list whose values are only 0, 1 and 2, in place. "In place" means rearranging
`nums` itself, and the follow-up asks for one pass and O(1) extra space.

| `nums` | Sorted |
|---|---|
| `[1, 2, 0, 2, 1, 0, 0]` | `[0, 0, 0, 1, 1, 2, 2]` |
| `[2, 0]` | `[0, 2]` |
| `[1, 1, 1]` | unchanged |
| `[2, 2, 1, 1, 0, 0]` | `[0, 0, 1, 1, 2, 2]` |

Edge cases: a single element, a colour that never appears (no 1s at all, say), and inputs that
are already sorted or exactly reversed.

## Brute force: sort, or count

`nums.sort()` is O(n log n) and solves it in one line, which is why the problem forbids it. A
general sort ignores the fact that there are only three values.

Knowing that, **counting sort** is the natural first answer: count each value, then overwrite.

```python
counts = [0, 0, 0]
for x in nums:
    counts[x] += 1
i = 0
for value in range(3):
    for _ in range(counts[value]):
        nums[i] = value
        i += 1
```

**O(n) time, O(1) extra space**, two passes. It's a good answer; say it first. The follow-up is
to do it in one pass, which counting can't, because it must see every value before writing
anything.

## The key insight: grow three regions at once

Sort while scanning. Keep the 0s found so far packed at the front and the 2s packed at the back,
with the 1s in between. Three [pointers](#/algo/learn/patterns/two-pointers) mark the borders,
and four regions stay true at every step:

| Indices | Holds |
|---|---|
| `0 .. low - 1` | 0s |
| `low .. mid - 1` | 1s |
| `mid .. high` | not examined yet |
| `high + 1 .. n - 1` | 2s |

At the start everything is unexamined (`low = mid = 0`, `high = n - 1`). Each step looks at
`nums[mid]` and shrinks the unexamined region by one:

- **A 0**: swap it with `nums[low]`, the first 1 (or itself, if there are no 1s yet). Now the 0s
  region and the 1s region have each moved one place right: `low += 1`, `mid += 1`.
- **A 1**: it is already in the right region. `mid += 1`.
- **A 2**: swap it with `nums[high]`, the last unexamined value, and `high -= 1`. The value that
  arrived at `mid` came from the unexamined region, so **don't move `mid`**: examine it next.

The loop ends when `mid > high`: nothing unexamined is left, and the three sorted regions cover
the list. This is the "Dutch national flag" partition, named for the flag's three bands.

Example 1, step by step (the swapped cells highlighted):

```array
values: 1 2 0 2 1 0 0
pointers: low=0 mid=0 high=6
caption: a 1: mid moves on
---
values: 1 2 0 2 1 0 0
pointers: low=0 mid=1 high=6
highlight: 1 6
caption: a 2: swap with high, then high = 5. mid stays
---
values: 1 0 0 2 1 0 2
pointers: low=0 mid=1 high=5
highlight: 0 1
caption: a 0 came back: swap with low, then low = 1, mid = 2
---
values: 0 1 0 2 1 0 2
pointers: low=1 mid=2 high=5
highlight: 1 2
caption: a 0: swap with low (a 1 comes back), low = 2, mid = 3
---
values: 0 0 1 2 1 0 2
pointers: low=2 mid=3 high=5
highlight: 3 5
caption: a 2: swap with high, then high = 4. The 0 that came back is next
---
values: 0 0 1 0 1 2 2
pointers: low=2 mid=3 high=4
highlight: 2 3
caption: a 0: swap with low, low = 3, mid = 4
---
values: 0 0 0 1 1 2 2
pointers: low=3 mid=4 high=4
caption: a 1: mid = 5
---
values: 0 0 0 1 1 2 2
pointers: low=3 mid=5 high=4
caption: mid > high: nothing left unexamined, sorted
```

## The solution

```solution
```

Why it is correct: each branch keeps the four regions true and either moves `mid` right or moves
`high` left, so the unexamined region shrinks by one per step and the loop ends after exactly n
steps. When it ends, the unexamined region is empty, and the list is 0s, then 1s, then 2s.

The two swaps differ for one reason. Everything between `low` and `mid` has been examined and is
a 1, so a swap with `low` brings back a known value. Everything from `mid` to `high` is unknown,
so a swap with `high` brings back a value nobody has looked at.

## Complexity

- **Time: O(n)**, one pass. Each step moves `mid` up or `high` down, and they meet after n steps.
- **Space: O(1) extra.** Three indices.

Counting sort, this partition and even the library sort all finish instantly on 300 values, so
the tests can't tell them apart by time and check correctness only. The interviewer wants the
one-pass partition without `sort()`, and an explanation of why `mid` stays after a swap with
`high`.

## Pitfalls and variations

- **Advancing `mid` after swapping with `high`.** The value that came back is skipped. On
  `[2, 0, 2, 0, 1, 0]`, a 0 would be left among the 1s.
- **Looping while `mid < high`.** The last unexamined value, at `mid == high`, is never looked at:
  `[1, 0]` stays as it is.
- **Unsigned indices in C++.** With `size_t high = n - 1`, a single 2 makes `high` wrap round to
  a huge number instead of -1. Use a signed `int`.
- **Partitioning is half of quicksort.** This is the three-way partition around a pivot (less
  than, equal to, greater than), which keeps quicksort fast on inputs with many equal values. See
  [sorting algorithms](#/algo/learn/data-structures/sorting-and-searching).
- **More than three colours.** With k colours, counting sort is O(n + k) and the usual answer. A
  partition per colour costs O(n · k).
- **Two-way versions** of the same idea: move all zeros to the end, or put even numbers before odd
  ones, with one pointer for the next slot and one scanning.
