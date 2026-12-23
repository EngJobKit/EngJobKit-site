You are given an integer array `nums` and an integer `k`. In one operation you choose two numbers
in the array that add up to `k` and remove both of them.

Return the largest number of operations you can perform. Each element can be removed only once,
but two different elements may hold the same value.

**Example 1**

```
Input:  nums = [2, 5, 4, 3, 1, 6], k = 7
Output: 3
```

Remove 2 and 5, then 4 and 3, then 1 and 6. Every number has been used.

**Example 2**

```
Input:  nums = [1, 4, 4, 1, 4], k = 5
Output: 2
```

Each operation needs a 1 and a 4. There are only two 1s, so one 4 is left over.

```array
label: nums
values: 1 4 4 1 4
highlight: 0 1 2 3
dim: 4
caption: two pairs of 1 + 4; the third 4 has no partner left
```

**Example 3**

```
Input:  nums = [5, 5, 5], k = 10
Output: 1
```

A 5 pairs with another 5. Three of them make one pair, with one 5 left over.

**Constraints**

- `1 <= len(nums) <= 10^5`
- `1 <= nums[i] <= 10^9`
- `1 <= k <= 10^9`
