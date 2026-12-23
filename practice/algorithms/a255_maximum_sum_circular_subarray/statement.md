The integer array `nums` is circular: after its last element comes its first element again.
Return the largest sum of a non-empty subarray of this circle.

A subarray of the circle is a run of consecutive elements that may wrap from the end of the array
around to the start, but it can use each element at most once, so it is never longer than
`len(nums)`.

**Example 1**

```
Input:  nums = [4, -1, -6, 2, 3]
Output: 9
```

`2 + 3 + 4 = 9`: the run starts at index 3 and wraps around to index 0.

```array
label: nums
values: 4 -1 -6 2 3
highlight: 3 4 0
dim: 1 2
caption: the best run wraps from the end to the start: 2 + 3 + 4 = 9
```

**Example 2**

```
Input:  nums = [6, -2, 3, -10]
Output: 7
```

`6 + (-2) + 3 = 7`, without wrapping. Wrapping around would have to include the -10.

**Example 3**

```
Input:  nums = [-4, -1, -7]
Output: -1
```

Every element is negative and the subarray can't be empty, so the best is the single largest
element.

**Constraints**

- `1 <= len(nums) <= 3 * 10^4`
- `-3 * 10^4 <= nums[i] <= 3 * 10^4`
