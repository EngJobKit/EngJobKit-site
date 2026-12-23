Given an integer array `nums`, move every `0` to the end of the array, keeping the other numbers
in the order they were in.

Change `nums` **in place**, without making a copy of the array: the method returns nothing, and
the tests check `nums` after the call.

**Example 1**

```
Input:  nums = [4, 0, 5, 0, 0, 3]
Output: [4, 5, 3, 0, 0, 0]
```

The non-zero numbers keep their order, 4 then 5 then 3, and the three zeros end up behind them.

```array
label: before
values: 4 0 5 0 0 3
highlight: 1 3 4
---
label: after
values: 4 5 3 0 0 0
highlight: 3..5
```

**Example 2**

```
Input:  nums = [0, 0, 7]
Output: [7, 0, 0]
```

**Example 3**

```
Input:  nums = [6, -2, 8]
Output: [6, -2, 8]
```

There are no zeros, so nothing moves. Negative numbers are not zeros.

**Constraints**

- `1 <= len(nums) <= 3 * 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`

**Follow-up:** can you do it in one pass, with as few writes to the array as possible?
