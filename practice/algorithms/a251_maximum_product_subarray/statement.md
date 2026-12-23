Given an integer array `nums`, find the non-empty contiguous subarray whose elements have the
largest product, and return that product.

**Example 1**

```
Input:  nums = [-2, 3, -4]
Output: 24
```

The whole array: the two negatives cancel, `-2 × 3 × -4 = 24`.

```array
label: nums
values: -2 3 -4
highlight: 0..2
caption: two negatives make a positive, so the whole array wins
```

**Example 2**

```
Input:  nums = [5, -1, 2, 0, 3]
Output: 5
```

`[5]` alone. Any subarray that crosses the 0 has product 0, and `[5, -1, 2]` is negative.

**Example 3**

```
Input:  nums = [-7]
Output: -7
```

The subarray can't be empty, so a lone negative number is its own answer.

**Constraints**

- `1 <= len(nums) <= 2 * 10^4`
- `-10 <= nums[i] <= 10`
- The product of every subarray of `nums` fits in a 32-bit signed integer.
