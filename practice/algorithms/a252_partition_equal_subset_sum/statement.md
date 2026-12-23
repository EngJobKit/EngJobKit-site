Given an array `nums` of positive integers, decide whether it can be split into two groups with
equal sums. Every element goes into exactly one of the two groups.

Return `True` if such a split exists, otherwise `False`.

**Example 1**

```
Input:  nums = [3, 1, 4, 2]
Output: True
```

`3 + 2 = 5` and `1 + 4 = 5`.

```array
label: nums
values: 3 1 4 2
highlight: 0 3
caption: the highlighted group and the rest both add up to 5
```

**Example 2**

```
Input:  nums = [2, 3, 9]
Output: False
```

The total is 14, so each group would need 7, but no group of these numbers adds up to 7.

**Example 3**

```
Input:  nums = [1, 2, 4]
Output: False
```

The total, 7, is odd, so two equal integer sums are impossible.

**Constraints**

- `1 <= len(nums) <= 200`
- `1 <= nums[i] <= 100`
