You are offered `n` jobs. Job `i` starts at time `startTime[i]`, ends at time `endTime[i]` and
pays `profit[i]`. You can work on only one job at a time. Choose a set of jobs, no two of which
overlap, and return the largest total profit you can earn.

A job that ends at time `t` does not overlap a job that starts at time `t`: you can finish one and
start the other at the same moment.

**Example 1**

```
Input:  startTime = [1, 3, 4, 6, 1], endTime = [4, 6, 7, 9, 2], profit = [30, 50, 20, 40, 10]
Output: 100
```

Take the jobs from 1 to 2 ($10), 3 to 6 ($50) and 6 to 9 ($40). The last two touch at time 6,
which is allowed.

```intervals
offered: [1,4] [3,6] [4,7] [6,9] [1,2]
chosen: [1,2] [3,6] [6,9]
caption: $10 + $50 + $40 = $100
```

**Example 2**

```
Input:  startTime = [1, 1, 3, 5], endTime = [9, 3, 5, 7], profit = [100, 30, 30, 30]
Output: 100
```

The three short jobs fit together for $90, but the long job alone pays $100.

**Example 3**

```
Input:  startTime = [1, 2, 3], endTime = [3, 4, 5], profit = [5, 6, 5]
Output: 10
```

The $6 job overlaps both others. Skipping it lets you do the first and last jobs, which touch at
time 3.

**Constraints**

- `1 <= n <= 5 * 10^4`, where `n = len(startTime) = len(endTime) = len(profit)`
- `1 <= startTime[i] < endTime[i] <= 10^9`
- `1 <= profit[i] <= 10^4`
