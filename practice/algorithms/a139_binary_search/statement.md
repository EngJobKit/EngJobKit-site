You are given a list of distinct integers `nums`, sorted from smallest to largest, and an integer
`target`. Return the index where `target` appears in `nums`, or `-1` if it doesn't appear.

Your algorithm must run in O(log n) time.

**Example 1**

```
Input:  nums = [-4, 0, 3, 8, 12, 17], target = 12
Output: 4
```

```array
label: nums
values: -4 0 3 8 12 17
highlight: 4
caption: 12 is at index 4
```

**Example 2**

```
Input:  nums = [-4, 0, 3, 8, 12, 17], target = 5
Output: -1
```

5 would sit between 3 and 8, but it isn't in the list.

**Example 3**

```
Input:  nums = [6], target = 6
Output: 0
```

A single element that matches.

**Constraints**

- `1 <= len(nums) <= 10^4`
- `-10^4 < nums[i], target < 10^4`
- The values of `nums` are distinct and sorted in ascending order.
