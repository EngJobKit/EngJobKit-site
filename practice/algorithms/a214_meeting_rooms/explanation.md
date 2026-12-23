## Understand the problem

One person, many meetings: the answer is `True` when no two meetings overlap in time. Two
meetings `a` and `b` overlap when each starts before the other ends:

```
a[0] < b[1] and b[0] < a[1]
```

Both comparisons are strict, so `[1, 3]` and `[3, 6]` don't clash: one ends as the other starts.

| `intervals` | Answer | Why |
|---|---|---|
| `[]` or `[[2, 7]]` | `True` | nothing to clash with |
| `[[6, 8], [1, 3], [3, 6]]` | `True` | back to back is fine |
| `[[1, 5], [4, 9]]` | `False` | they share the time from 4 to 5 |
| `[[3, 7], [3, 7]]` | `False` | the same slot twice |
| `[[4, 10], [5, 6]]` | `False` | one inside the other |

The input isn't sorted, so two clashing meetings can be anywhere in the list.

## Brute force

Compare every pair with the test above:

```python
for i in range(len(intervals)):
    for j in range(i + 1, len(intervals)):
        a, b = intervals[i], intervals[j]
        if a[0] < b[1] and b[0] < a[1]:
            return False
return True
```

That's **O(n²)**: for 10,000 meetings, 50 million pairs, several seconds in Python. When there's no
clash, it has to check every single pair to be sure.

## The key insight: sort, then compare neighbours

Put the meetings in order of start time. Now, for any meeting, every later one starts at or after
it, so half of the overlap test is automatic: a later meeting `b` clashes with an earlier `a`
exactly when `b` starts before `a` ends.

Better still, only **neighbours** need checking. Suppose meeting `i` clashes with some earlier
meeting `j` that isn't its neighbour. Meeting `i - 1` starts between the two, at or after `j`
starts and no later than `i` starts, and `i` starts before `j` ends, so `i - 1` also starts
before `j` ends: `i - 1` clashes with `j` too. Repeat the argument and you reach a clash between
two neighbours. So if no neighbours clash, nothing does.

```intervals
as given: [9,12] [13,15] [11,14]
sorted: [9,12] [11,14] [13,15]
caption: sorted by start, each meeting only needs comparing with the one before it
```

Example 1, sorted: `[9, 12]`, `[11, 14]`, `[13, 15]`. The second starts at 11, before the first
ends at 12: a clash, found at the first comparison.

## The solution

```solution
```

**Why it's correct.** After sorting, a meeting can only clash with an earlier one by starting
before it ends, and by the argument above, any clash shows up between neighbours.
`pairwise(meetings)` yields every neighbouring pair `(a, b)`, so `all()` is `False` exactly when
there is a clash, and it stops at the first one.

Details that matter:

- **Touching is fine.** The test is `b[0] >= a[1]`; written the other way round, a clash is
  `b[0] < a[1]`, strictly. With `>` (or `<=` for the clash), back-to-back meetings count as
  clashes and Example 2 returns `False`.
- **Sorting the pairs** with plain `sorted()` orders by start and then by end, which is all
  that's needed; only the start matters for the argument.
- **Zero or one meeting** gives no pairs, and `all()` of nothing is `True`, so there's no special
  case.

## Complexity

- **Time: O(n log n)** for the sort. The pass is O(n).
- **Space: O(n)** for the sorted copy. Sorting in place (`intervals.sort()`) uses O(1) extra
  besides the sort itself, but reorders the caller's list.

A pairwise check can be faster on lucky inputs, when a clash sits at the front of the list, but
its worst case, no clash at all, is the common answer.

## Pitfalls and variations

- **Comparing with the wrong neighbour.** Without sorting first, comparing each meeting with the
  one listed before it misses clashes between meetings far apart in the list.
- **Sorting by end instead of start** also works: then a clash shows up as a meeting that starts
  before the previous one ends. Don't mix the two.
- **Which meetings clash?** Return the pair `meetings[i - 1], meetings[i]` instead of `False`. To
  list every clashing pair, the output itself can be O(n²).
- **Meetings arrive one at a time** (a booking system): keep the accepted meetings sorted, and
  check a new one against its two neighbours with binary search: O(log n) to find them, plus the
  cost of inserting into the sorted structure.
- **How many rooms do the meetings need?** That's
  [Meeting Rooms II](#/algo/problem/a215_meeting_rooms_ii). This problem asks whether one room is
  enough.
- Related: [Merge Intervals](#/algo/problem/a16_merge_intervals) and
  [Non-overlapping Intervals](#/algo/problem/a17_non_overlapping_intervals) also start by
  sorting. See the [intervals pattern](#/algo/learn/patterns/intervals).
