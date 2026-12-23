Given an integer array `nums` sorted in non-decreasing order, return a new array holding the
square of every element, also sorted in non-decreasing order.

**Example 1**

```
Input:  nums = [-5, -2, 0, 3, 4]
Output: [0, 4, 9, 16, 25]
```

The squares in place are `[25, 4, 0, 9, 16]`: squaring turns the negative numbers' order around,
so the result has to be rearranged.

```array
label: nums
values: -5 -2 0 3 4
---
label: squares
values: 25 4 0 9 16
highlight: 0 1
caption: the squares of -5 and -2 come out in decreasing order
```

**Example 2**

```
Input:  nums = [-6, -1, 2, 2, 7]
Output: [1, 4, 4, 36, 49]
```

Equal values keep both their squares.

**Example 3**

```
Input:  nums = [-3, -3, -1]
Output: [1, 9, 9]
```

With only negative numbers, the squares come out in exactly the reverse order.

**Constraints**

- `1 <= len(nums) <= 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `nums` is sorted in non-decreasing order.

**Follow-up:** squaring every element and sorting is O(n log n). Can you do it in O(n)?
