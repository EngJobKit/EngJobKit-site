Given an integer array `nums`, return its **pivot index**: an index `i` where the sum of the
elements strictly to the left of `i` equals the sum of the elements strictly to the right of it.
`nums[i]` itself belongs to neither side.

If there are several pivot indices, return the leftmost one. If there is none, return `-1`.

At the edges, one side is empty and its sum is 0: index 0 has nothing to its left, and the last
index has nothing to its right.

**Example 1**

```
Input:  nums = [2, 4, 1, 3, 3]
Output: 2
```

Left of index 2: 2 + 4 = 6. Right of it: 3 + 3 = 6. Indices 0 and 1 don't balance (0 against 11,
2 against 7).

```array
label: nums
values: 2 4 1 3 3
pointers: i=2
highlight: 0 1 3 4
caption: 2 + 4 = 6 on the left, 3 + 3 = 6 on the right
```

**Example 2**

```
Input:  nums = [5, -3, 3]
Output: 0
```

Index 0 has nothing on its left (sum 0), and -3 + 3 = 0 on its right.

**Example 3**

```
Input:  nums = [1, 2, 3]
Output: -1
```

The left and right sums are 0 and 5, then 1 and 3, then 3 and 0: no index balances.

**Constraints**

- `1 <= len(nums) <= 2 * 10^4`
- `-1000 <= nums[i] <= 1000`
