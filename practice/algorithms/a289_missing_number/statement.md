`nums` holds `n` different numbers, all taken from the range 0 to `n`. That range has `n + 1`
numbers, so exactly one of them isn't in the list. Return it.

**Example 1**

```
Input:  nums = [4, 0, 3, 1]
Output: 2
```

There are 4 numbers, so the range is 0 to 4. 0, 1, 3 and 4 are there; 2 isn't.

```array
label: 0..4
values: 0 1 2 3 4
highlight: 2
dim: 0 1 3 4
caption: every number of the range except 2 appears in nums
```

**Example 2**

```
Input:  nums = [1, 2]
Output: 0
```

**Example 3**

```
Input:  nums = [0]
Output: 1
```

With one number the range is 0 to 1, and the missing one can be `n` itself.

**Constraints**

- `n == len(nums)`
- `1 <= n <= 2 * 10^4`
- `0 <= nums[i] <= n`
- All the numbers in `nums` are different.

**Follow-up:** can you find it in O(n) time using only O(1) extra space?
