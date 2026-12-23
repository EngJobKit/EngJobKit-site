You are given an integer array `nums` sorted in non-decreasing order (values may repeat) and an
integer `target`. Return `[first, last]`: the index of the first and of the last occurrence of
`target` in `nums`. If `target` doesn't appear, return `[-1, -1]`.

Your algorithm must run in O(log n) time.

**Example 1**

```
Input:  nums = [1, 3, 3, 3, 6, 9], target = 3
Output: [1, 3]
```

```array
label: nums
values: 1 3 3 3 6 9
highlight: 1..3
caption: the 3s run from index 1 to index 3
```

**Example 2**

```
Input:  nums = [1, 3, 3, 3, 6, 9], target = 4
Output: [-1, -1]
```

4 would sit between the 3s and the 6, but it isn't there.

**Example 3**

```
Input:  nums = [7, 7, 7, 7], target = 7
Output: [0, 3]
```

Every element is the target.

**Constraints**

- `0 <= len(nums) <= 10^5`
- `-10^9 <= nums[i], target <= 10^9`
- `nums` is sorted in non-decreasing order.
