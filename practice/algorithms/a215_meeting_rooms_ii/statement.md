You are given a list of meetings, `intervals`, where `intervals[i] = [start_i, end_i]`. Return the
smallest number of rooms that can hold all of them, so that no room ever has two meetings at once.

A meeting uses its room from its start time up to its end time. A room is free again the moment
its meeting ends, so a meeting that starts at time `t` can use a room whose meeting ends at `t`.

**Example 1**

```
Input:  intervals = [[4, 8], [1, 10], [9, 12], [2, 5], [5, 9]]
Output: 3
```

Between 4 and 5, three meetings are running: `[1, 10]`, `[2, 5]` and `[4, 8]`. At 5, `[2, 5]` ends
and `[5, 9]` takes its room, so three rooms are always enough.

```intervals
meetings: [4,8] [1,10] [9,12] [2,5] [5,9]
caption: never more than three meetings at once
```

**Example 2**

```
Input:  intervals = [[10, 20], [20, 30], [0, 10]]
Output: 1
```

Each meeting starts exactly when another ends, so one room serves them all in turn.

**Example 3**

```
Input:  intervals = [[2, 3], [2, 3], [2, 3], [1, 4]]
Output: 4
```

All four meetings are running between 2 and 3.

**Constraints**

- `1 <= len(intervals) <= 10^4`
- `0 <= start_i < end_i <= 10^6`
