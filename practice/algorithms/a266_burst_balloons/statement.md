A row of balloons is numbered `nums[0]` to `nums[n - 1]`. You burst them one at a time, in any
order you like, until none are left. Bursting a balloon earns its number times the numbers of
the two balloons currently beside it. A side with no balloon left (past either end of the row)
counts as `1`. Once a balloon is gone, the two balloons that were beside it are now neighbors.

Return the most coins you can earn by bursting every balloon.

**Example 1**

```
Input:  nums = [4, 1, 6, 2]
Output: 84
```

Burst the 1 first (4 × 1 × 6 = 24), then the 6 (4 × 6 × 2 = 48), then the 2 (4 × 2 × 1 = 8),
and the 4 last (1 × 4 × 1 = 4): 24 + 48 + 8 + 4 = 84. Bursting from left to right earns only
4 + 6 + 12 + 2 = 24.

```array
label: nums
values: 4 1 6 2
highlight: 1
caption: the 1 goes first: its neighbors 4 and 6 earn 4 × 1 × 6 = 24
---
label: nums
values: 4 6 2
highlight: 1
caption: then the 6, between 4 and 2: 48
```

**Example 2**

```
Input:  nums = [9, 9]
Output: 90
```

Whichever 9 goes first sits next to the other one: 1 × 9 × 9 = 81. The last one earns
1 × 9 × 1 = 9.

**Example 3**

```
Input:  nums = [3, 0, 7]
Output: 28
```

Burst the 0 first, for nothing, so that the 3 and the 7 become neighbors: then 1 × 3 × 7 = 21
and 1 × 7 × 1 = 7.

**Constraints**

- `1 <= len(nums) <= 300`
- `0 <= nums[i] <= 100`
