Given an integer array `nums` and an integer `k`, return `True` if two different indices `i` and
`j` hold the same value and are at most `k` apart (`nums[i] == nums[j]` and `abs(i - j) <= k`).
Otherwise return `False`.

**Example 1**

```
Input:  nums = [4, 7, 2, 7], k = 2
Output: True
```

The two 7s are at indices 1 and 3, which are 2 apart.

**Example 2**

```
Input:  nums = [5, 1, 8, 5], k = 2
Output: False
```

The only equal values are the 5s at indices 0 and 3, which are 3 apart: too far.

**Example 3**

```
Input:  nums = [2, 8, 3, 2, 1, 2], k = 2
Output: True
```

The 2s at indices 0 and 3 are 3 apart, too far, but the 2s at indices 3 and 5 are only 2 apart.

```array
label: nums
values: 2 8 3 2 1 2
highlight: 3 5
dim: 0
caption: indices 3 and 5 hold equal values 2 apart
```

**Constraints**

- `1 <= len(nums) <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `0 <= k <= 10^5`
