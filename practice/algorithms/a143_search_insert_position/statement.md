You are given a list of distinct integers `nums`, sorted in ascending order, and an integer
`target`. If `target` is in `nums`, return its index. If it isn't, return the index where it would
have to be inserted to keep `nums` sorted.

Your algorithm must run in O(log n) time.

**Example 1**

```
Input:  nums = [2, 5, 8, 13], target = 8
Output: 2
```

8 is in the list, at index 2.

**Example 2**

```
Input:  nums = [2, 5, 8, 13], target = 10
Output: 3
```

10 isn't in the list. It belongs between 8 and 13, so it would go in at index 3.

```array
label: nums
values: 2 5 8 13
pointers: insert=3
caption: 10 would go before 13, at index 3
```

**Example 3**

```
Input:  nums = [2, 5, 8, 13], target = 20
Output: 4
```

20 is larger than every value, so it would go at the end, index 4 (one past the last index).

**Constraints**

- `1 <= len(nums) <= 10^4`
- `-10^4 <= nums[i], target <= 10^4`
- The values of `nums` are distinct and sorted in ascending order.
