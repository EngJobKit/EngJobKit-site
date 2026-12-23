An array of distinct integers was sorted in ascending order and then **rotated**: some number of
elements were taken off its end and moved, in the same order, to the front. For example,
`[1, 3, 5, 7, 9]` with its last two elements moved becomes `[7, 9, 1, 3, 5]`. Moving none of them,
or all of them, leaves the array sorted.

Given the rotated array `nums`, return its smallest value.

Your algorithm must run in O(log n) time.

**Example 1**

```
Input:  nums = [5, 7, 9, 1, 3]
Output: 1
```

```array
label: nums
values: 5 7 9 1 3
highlight: 3
caption: two sorted runs, 5 7 9 and 1 3; the smallest value starts the second
```

**Example 2**

```
Input:  nums = [6, 8, 11, 14, 17, 2]
Output: 2
```

Only one element was moved: the smallest value ended up last.

**Example 3**

```
Input:  nums = [3, 6, 9, 12]
Output: 3
```

The array is not rotated (or rotated all the way round), so the smallest value is the first.

**Constraints**

- `1 <= len(nums) <= 5000`
- `-5000 <= nums[i] <= 5000`
- All values of `nums` are distinct.
- `nums` is an ascending array, possibly rotated.
