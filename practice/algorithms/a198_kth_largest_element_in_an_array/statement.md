Given an integer array `nums` and an integer `k`, return the `k`-th largest element of `nums`: the
value that would be at position `k` (counting from 1) if `nums` were sorted from largest to
smallest.

Equal values count separately. In `[5, 5, 3]` the largest is 5, the 2nd largest is also 5, and the
3rd largest is 3.

Can you do it without sorting the whole array?

**Example 1**

```
Input:  nums = [7, 2, 9, 4, 1], k = 2
Output: 7
```

From largest to smallest the values are 9, 7, 4, 2, 1. The 2nd is 7.

**Example 2**

```
Input:  nums = [4, 6, 6, 1, 6, 3, 2], k = 4
Output: 4
```

The three 6s take positions 1 to 3, so the 4th largest is 4.

```array
label: sorted
values: 6 6 6 4 3 2 1
pointers: kth=3
highlight: 3
caption: Example 2 sorted from largest to smallest: the 4th value is at index 3
```

**Example 3**

```
Input:  nums = [-3], k = 1
Output: -3
```

**Constraints**

- `1 <= k <= len(nums) <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
