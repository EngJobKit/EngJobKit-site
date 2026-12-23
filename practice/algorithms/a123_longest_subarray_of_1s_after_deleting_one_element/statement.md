You are given an array `nums` of 0s and 1s, and you **must** delete exactly one element from it.
Return the length of the longest run of consecutive 1s in the array that remains. If no 1s remain,
return `0`.

**Example 1**

```
Input:  nums = [1, 1, 0, 1, 1, 1, 0, 1]
Output: 5
```

Deleting the 0 at index 2 joins `1, 1` and `1, 1, 1` into a run of 5. Deleting the other 0 joins
`1, 1, 1` and `1`, a run of only 4.

```array
label: nums
values: 1 1 0 1 1 1 0 1
highlight: 0 1 3 4 5
dim: 2
caption: delete index 2: the 1s on both sides join into a run of 5
```

**Example 2**

```
Input:  nums = [1, 1, 1]
Output: 2
```

One element must go even though every element is a 1.

**Example 3**

```
Input:  nums = [0, 0, 0]
Output: 0
```

No 1s at all.

**Constraints**

- `1 <= len(nums) <= 10^5`
- `nums[i]` is `0` or `1`.
