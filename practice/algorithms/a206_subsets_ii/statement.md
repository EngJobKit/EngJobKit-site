You are given a list `nums` of integers, which may contain repeated values. Return every
distinct subset of it: every selection of zero or more of its elements, where two selections
that hold the same values the same number of times count as one subset.

So for `nums = [2, 2]` the subsets are `[]`, `[2]` and `[2, 2]`. Picking the first 2 or the
second gives the same subset `[2]`, and it may appear only once in your answer. The empty subset
and the whole of `nums` both count.

Return the subsets in any order, and the numbers inside each subset in any order.

**Example 1**

```
Input:  nums = [5, 1, 5]
Output: [[], [1], [1, 5], [1, 5, 5], [5], [5, 5]]
```

A subset is fixed by how many copies of each value it takes: the 1 zero times or once, the 5
zero, one or two times. That makes 2 × 3 = 6 subsets.

```grid
collabels: 1s 5s
rowlabels: [] [5] [5,5] [1] [1,5] [1,5,5]
0 0
0 1
0 2
1 0
1 1
1 2
caption: each subset of [5, 1, 5] as a count of 1s and a count of 5s
```

**Example 2**

```
Input:  nums = [-3, -3, -3]
Output: [[], [-3], [-3, -3], [-3, -3, -3]]
```

Three copies of one value make four subsets, one for each count from 0 to 3.

**Example 3**

```
Input:  nums = [6, 0]
Output: [[], [6], [0], [6, 0]]
```

Without repeated values, every selection is a different subset.

**Constraints**

- `1 <= len(nums) <= 24`
- `-10 <= nums[i] <= 10`
- No test has more than 2,500 subsets in its answer.
