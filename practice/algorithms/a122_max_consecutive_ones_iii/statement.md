You are given an array `nums` of 0s and 1s and an integer `k`. You may change at most `k` of the
0s into 1s. Return the length of the longest run of consecutive 1s you can end up with.

**Example 1**

```
Input:  nums = [1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1], k = 1
Output: 5
```

Change the 0 at index 9: indices 6 to 10 become `1, 1, 1, 1, 1`. Changing the 0 at index 1
instead gives a run of only 4.

```array
label: nums
values: 1 0 1 1 0 0 1 1 1 0 1
highlight: 6..10
caption: one change, at index 9, joins 1 1 1 and 1 into a run of 5
```

**Example 2**

```
Input:  nums = [0, 0, 1, 1, 0, 1, 1, 1, 0], k = 0
Output: 3
```

With no changes allowed, the answer is the longest run already there: indices 5 to 7.

**Example 3**

```
Input:  nums = [0, 1, 0, 0, 1], k = 3
Output: 5
```

There are only three 0s, so all of them can change.

**Constraints**

- `1 <= len(nums) <= 10^5`
- `nums[i]` is `0` or `1`.
- `0 <= k <= len(nums)`
