You are given a list of `intervals`, where `intervals[i] = [left_i, right_i]` covers every integer
from `left_i` to `right_i`, both ends included. Its **size** is the number of integers it covers,
`right_i - left_i + 1`.

You are also given a list of `queries`. For each query `q`, find the smallest size of an interval
that contains `q` (that is, `left_i <= q <= right_i`), or `-1` if no interval contains it. Return
the answers in the same order as the queries.

**Example 1**

```
Input:  intervals = [[2, 5], [3, 4], [6, 9], [1, 10]], queries = [3, 5, 7, 11]
Output: [2, 4, 4, -1]
```

```intervals
intervals: [2,5] [3,4] [6,9] [1,10]
caption: 3 is in [3,4], [2,5] and [1,10]; 11 is in none of them
```

- 3 is inside `[3, 4]` (size 2), `[2, 5]` (size 4) and `[1, 10]` (size 10): the answer is 2.
- 5 is inside `[2, 5]` and `[1, 10]`: 4. The interval `[3, 4]` ended at 4.
- 7 is inside `[6, 9]` and `[1, 10]`: 4.
- No interval reaches 11: -1.

**Example 2**

```
Input:  intervals = [[5, 5], [1, 8], [4, 6]], queries = [5, 2, 6, 5]
Output: [1, 8, 3, 1]
```

`[5, 5]` covers only 5, so its size is 1. Queries can come in any order and repeat; each answer
goes in its query's position.

**Example 3**

```
Input:  intervals = [[10, 20]], queries = [9, 10, 20, 21]
Output: [-1, 11, 11, -1]
```

Both ends belong to the interval, which covers 11 integers.

**Constraints**

- `1 <= len(intervals) <= 10^5`
- `1 <= len(queries) <= 10^5`
- `1 <= left_i <= right_i <= 10^7`
- `1 <= queries[j] <= 10^7`
