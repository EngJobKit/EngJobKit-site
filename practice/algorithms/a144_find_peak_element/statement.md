A **peak** in an array is an element that is strictly larger than its neighbors. You are given an
integer array `nums` in which no two neighboring elements are equal. Treat the positions just
outside the array, `nums[-1]` and `nums[n]`, as minus infinity: an element at either end only has
to beat its one real neighbor.

Return the index of a peak. If there are several, any one of them is accepted.

Your algorithm must run in O(log n) time.

**Example 1**

```
Input:  nums = [2, 4, 7, 3]
Output: 2
```

7 is larger than 4 and 3. It is the only peak.

**Example 2**

```
Input:  nums = [5, 1, 6, 2, 8, 0]
Output: 2
```

```array
label: nums
values: 5 1 6 2 8 0
highlight: 0 2 4
caption: three peaks: 5 (its left is minus infinity), 6 and 8
```

Indices 0, 2 and 4 are all peaks, and any of them is accepted.

**Example 3**

```
Input:  nums = [3, 5, 8, 12]
Output: 3
```

The values only rise, so the last one is the peak: its right neighbor is minus infinity.

**Constraints**

- `1 <= len(nums) <= 1000`
- `-(2^31 - 1) <= nums[i] <= 2^31 - 1`
- `nums[i] != nums[i + 1]` for every valid `i`
