A list `nums` holds `n` objects, each coloured red, white or blue, written as `0` (red), `1`
(white) and `2` (blue). Sort it in place so that all the reds come first, then all the whites,
then all the blues. The method returns nothing; the tests read `nums` after the call.

Don't use the library's sort. The tests can only check the result, but the interviewer is after
a single pass over the list with O(1) extra space.

**Example 1**

```
Input:  nums = [1, 2, 0, 2, 1, 0, 0]
Output: [0, 0, 0, 1, 1, 2, 2]
```

Three 0s, two 1s and two 2s, grouped in that order.

```array
label: before
values: 1 2 0 2 1 0 0
---
label: after
values: 0 0 0 1 1 2 2
caption: reds (0), then whites (1), then blues (2)
```

**Example 2**

```
Input:  nums = [2, 2, 1]
Output: [1, 2, 2]
```

There are no 0s; the 1 moves in front of the 2s.

**Example 3**

```
Input:  nums = [0, 1, 0, 1]
Output: [0, 0, 1, 1]
```

**Constraints**

- `1 <= n <= 300`
- `nums[i]` is `0`, `1` or `2`.
