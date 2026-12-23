Given an array `nums` that holds only 0s and 1s, return the length of the longest contiguous
subarray with as many 0s as 1s. If there is no such subarray, return 0.

**Example 1**

```
Input:  nums = [1, 1, 0, 1]
Output: 2
```

`[1, 0]` (indices 1 and 2) and `[0, 1]` (indices 2 and 3) are balanced. No longer subarray is:
the whole array has three 1s and one 0.

**Example 2**

```
Input:  nums = [0, 0, 1, 0, 1, 1, 0]
Output: 6
```

The first six elements hold three 0s and three 1s, and so do the last six. The whole array has
four 0s and three 1s.

```array
label: nums
values: 0 0 1 0 1 1 0
highlight: 0..5
caption: three 0s and three 1s in indices 0 to 5
```

**Example 3**

```
Input:  nums = [1, 1, 1]
Output: 0
```

There are no 0s at all, so no subarray is balanced.

**Constraints**

- `1 <= len(nums) <= 10^5`
- Every `nums[i]` is `0` or `1`.
