You are given an integer array `nums` sorted in non-decreasing order. Remove the duplicates in
place so that each distinct value appears only once, keeping the values in their original order,
and return `k`, the number of distinct values.

After the call, the first `k` elements of `nums` must be the distinct values in increasing order.
What the rest of the array holds doesn't matter. The tests check `nums` after the call: they work
out `k` themselves and compare the first `k` elements.

**Example 1**

```
Input:  nums = [3, 3, 5]
Output: k = 2, nums = [3, 5, _]
```

The distinct values are 3 and 5. `_` marks a slot whose value doesn't matter.

**Example 2**

```
Input:  nums = [-2, -2, 0, 1, 1, 1, 4, 4]
Output: k = 4, nums = [-2, 0, 1, 4, _, _, _, _]
```

```array
label: nums
values: -2 -2 0 1 1 1 4 4
highlight: 0 2 3 6
caption: before: the first copy of each value is highlighted
---
label: nums
values: -2 0 1 4 _ _ _ _
highlight: 0..3
caption: after: the k = 4 distinct values fill the front, in order
```

**Example 3**

```
Input:  nums = [2, 4, 8]
Output: k = 3, nums = [2, 4, 8]
```

There are no duplicates, so the array stays as it is.

**Constraints**

- `1 <= len(nums) <= 3 * 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `nums` is sorted in non-decreasing order.
- Use O(1) extra memory: change `nums` itself rather than building a new list.
