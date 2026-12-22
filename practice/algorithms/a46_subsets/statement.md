You are given a list `nums` of distinct integers. Return every subset of it: every selection of
zero or more of its elements.

A subset has no order, so `[3, 8]` and `[8, 3]` are the same subset and only one of them may
appear in your answer. The empty subset `[]` and the whole of `nums` both count.

Return the subsets in any order, and the numbers inside each subset in any order.

**Example 1**

```
Input:  nums = [3, 8, 5]
Output: [[], [3], [3, 8], [3, 8, 5], [3, 5], [8], [8, 5], [5]]
```

Each number is either taken or left out:

```grid
collabels: 3 8 5
rowlabels: [] [3] [8] [5] [3,8] [3,5] [8,5] [3,8,5]
_ _ _
3 _ _
_ 8 _
_ _ 5
3 8 _
3 _ 5
_ 8 5
3 8 5
caption: the 8 subsets of [3, 8, 5], one per row
```

**Example 2**

```
Input:  nums = [-4]
Output: [[], [-4]]
```

One element gives two subsets: without it and with it.

**Constraints**

- `0 <= len(nums) <= 12`
- `-100 <= nums[i] <= 100`
- The integers in `nums` are all different.
