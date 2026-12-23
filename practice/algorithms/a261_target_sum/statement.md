You are given an array of non-negative integers `nums` and an integer `target`. Put a `+` or a
`-` sign in front of every number, then add them all up. Return the number of different ways to
choose the signs so that the total equals `target`.

Two ways are different if some position has a different sign, even when the numbers there are
equal (so `+0` and `-0` count as two ways).

**Example 1**

```
Input:  nums = [1, 2, 3, 4], target = 2
Output: 2
```

`-1 + 2 - 3 + 4 = 2` and `+1 + 2 + 3 - 4 = 2`.

**Example 2**

```
Input:  nums = [5], target = -5
Output: 1
```

Only `-5` works.

**Example 3**

```
Input:  nums = [0, 0, 1], target = 1
Output: 4
```

The `1` must be positive, and each `0` can take either sign: 2 × 2 = 4 ways.

**Example 4**

```
Input:  nums = [3, 5], target = 1
Output: 0
```

The four totals are 8, -2, 2 and -8.

**Constraints**

- `1 <= len(nums) <= 30`
- `0 <= nums[i] <= 1000`
- `0 <= sum(nums) <= 1000`
- `-1000 <= target <= 1000`
