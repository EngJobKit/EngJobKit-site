You are given an integer array `nums` and an integer `k`. Among all contiguous subarrays of
length exactly `k`, find the one with the largest average, and return that average. Answers within
`10^-5` of the exact value are accepted.

**Example 1**

```
Input:  nums = [2, 7, -1, 4, 9, -3], k = 2
Output: 6.5
```

The pairs sum to 9, 6, 3, 13 and 6. The largest, `4 + 9 = 13`, gives an average of 6.5.

```array
label: nums
values: 2 7 -1 4 9 -3
highlight: 3 4
caption: (4 + 9) / 2 = 6.5
```

**Example 2**

```
Input:  nums = [-4, -2, -8], k = 2
Output: -3.0
```

Every average is negative; the largest is `(-4 + -2) / 2 = -3`.

**Example 3**

```
Input:  nums = [5], k = 1
Output: 5.0
```

**Constraints**

- `1 <= k <= len(nums) <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
