You are given an integer array `nums` sorted in non-decreasing order. Remove extra copies in
place so that each distinct value appears **at most twice**, keeping the elements in their
original order, and return `k`, the number of elements that remain.

After the call, the first `k` elements of `nums` must hold the result. What the rest of the array
holds doesn't matter. The tests check `nums` after the call: they work out `k` themselves and
compare the first `k` elements.

**Example 1**

```
Input:  nums = [2, 2, 2, 3]
Output: k = 3, nums = [2, 2, 3, _]
```

The value 2 appears three times, so one copy goes. `_` marks a slot whose value doesn't matter.

**Example 2**

```
Input:  nums = [0, 0, 1, 1, 1, 1, 5, 6, 6, 6]
Output: k = 7, nums = [0, 0, 1, 1, 5, 6, 6, _, _, _]
```

```array
label: nums
values: 0 0 1 1 1 1 5 6 6 6
dim: 4 5 9
caption: before: the copies past the second of each value (dimmed) go
---
label: nums
values: 0 0 1 1 5 6 6 _ _ _
highlight: 0..6
caption: after: k = 7, each value at most twice, in order
```

**Example 3**

```
Input:  nums = [-1, 0, 0, 3]
Output: k = 4, nums = [-1, 0, 0, 3]
```

No value appears more than twice, so nothing is removed.

**Constraints**

- `1 <= len(nums) <= 3 * 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `nums` is sorted in non-decreasing order.
- Use O(1) extra memory: change `nums` itself rather than building a new list.
