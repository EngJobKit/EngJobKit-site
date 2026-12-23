You are given a list of meetings, `intervals`, where `intervals[i] = [start_i, end_i]`. Return
`True` if one person can go to all of them, and `False` if any two of them clash.

A meeting runs from its start time up to its end time. Two meetings clash when one starts before
the other has ended. A meeting that starts at the exact moment another ends doesn't clash with it:
you can walk straight from one to the next.

**Example 1**

```
Input:  intervals = [[9, 12], [13, 15], [11, 14]]
Output: False
```

`[11, 14]` starts at 11, before `[9, 12]` ends at 12 (and it is still going when `[13, 15]`
starts).

```intervals
meetings: [9,12] [13,15] [11,14]
caption: [11,14] overlaps both of the others
```

**Example 2**

```
Input:  intervals = [[6, 8], [1, 3], [3, 6]]
Output: True
```

In time order they are `[1, 3]`, `[3, 6]`, `[6, 8]`: each starts exactly when the one before it
ends.

**Example 3**

```
Input:  intervals = [[4, 10], [5, 6]]
Output: False
```

`[5, 6]` lies entirely inside `[4, 10]`.

**Constraints**

- `0 <= len(intervals) <= 10^4`
- `0 <= start_i < end_i <= 10^6`
