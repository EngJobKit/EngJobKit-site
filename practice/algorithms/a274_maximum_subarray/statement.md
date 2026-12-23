You are given an integer array `nums`. A subarray is a run of one or more neighboring elements.
Return the largest sum that any subarray of `nums` adds up to.

The subarray can't be empty, so when every number is negative the answer is negative too.

**Example 1**

```
Input:  nums = [3, -4, 2, 5, -1, 4, -7, 2]
Output: 10
```

The subarray `[2, 5, -1, 4]` sums to 10. Taking the 3 as well would also bring in the -4, a net
loss of 1.

```array
label: nums
values: 3 -4 2 5 -1 4 -7 2
highlight: 2..5
caption: 2 + 5 - 1 + 4 = 10
```

**Example 2**

```
Input:  nums = [-3, -1, -2]
Output: -1
```

Every subarray has a negative sum, and the least negative is `[-1]` on its own.

**Example 3**

```
Input:  nums = [4, -1, 2]
Output: 5
```

The whole array wins: crossing the -1 to pick up the 2 is worth it, since 4 - 1 + 2 = 5 is more
than 4.

**Constraints**

- `1 <= len(nums) <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
