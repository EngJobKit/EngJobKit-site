You are given an array of **positive** integers `nums` and a positive integer `target`. Return the
length of the shortest contiguous subarray whose sum is **at least** `target`. If no subarray
reaches `target`, return `0`.

**Example 1**

```
Input:  target = 9, nums = [3, 1, 4, 1, 5, 2]
Output: 3
```

`[4, 1, 5]` sums to 10. No two neighbors sum to more than 7, so nothing shorter works.
`[3, 1, 4, 1]` also reaches 9, but it is longer.

```array
label: nums
values: 3 1 4 1 5 2
highlight: 2..4
caption: 4 + 1 + 5 = 10 >= 9, in three elements
```

**Example 2**

```
Input:  target = 6, nums = [1, 6, 2]
Output: 1
```

The 6 reaches the target on its own.

**Example 3**

```
Input:  target = 20, nums = [2, 3, 4]
Output: 0
```

Even the whole array sums to only 9.

**Constraints**

- `1 <= target <= 10^9`
- `1 <= len(nums) <= 10^5`
- `1 <= nums[i] <= 10^4`

**Follow-up:** once you have an O(n) solution, can you also find one that runs in O(n log n)?
