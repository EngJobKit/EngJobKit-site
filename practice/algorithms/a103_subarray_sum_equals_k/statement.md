Given an integer array `nums` and an integer `k`, return how many contiguous, non-empty subarrays
of `nums` add up to exactly `k`.

Subarrays at different positions count separately, even if they hold the same values.

**Example 1**

```
Input:  nums = [2, 1, 3, -1, 1], k = 3
Output: 4
```

The four subarrays are `[2, 1]`, `[3]`, `[1, 3, -1]` and `[3, -1, 1]`. The negative number lets
`[1, 3, -1]` reach 3 even though `[1, 3]` overshoots.

```array
label: nums
values: 2 1 3 -1 1
highlight: 1..3
caption: one of the four: 1 + 3 + (-1) = 3
```

**Example 2**

```
Input:  nums = [1, 1, 1, 1], k = 2
Output: 3
```

`[1, 1]` starting at index 0, 1 or 2: three different positions.

**Example 3**

```
Input:  nums = [0, 0], k = 0
Output: 3
```

Each `[0]` on its own, and `[0, 0]`.

**Constraints**

- `1 <= len(nums) <= 2 * 10^4`
- `-1000 <= nums[i] <= 1000`
- `-10^7 <= k <= 10^7`
- The answer fits in a 32-bit signed integer.
