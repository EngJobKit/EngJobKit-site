Given an unsorted integer array `nums`, return the smallest positive integer that does **not**
appear in it.

Your solution should run in O(n) time and use O(1) extra space; you may change `nums` itself. The
tests can't measure memory, and sorting is fast enough to pass them, so meeting those limits is
up to you, as it would be in an interview.

**Example 1**

```
Input:  nums = [2, 3, -1, 1]
Output: 4
```

1, 2 and 3 are all present, so the smallest missing positive is 4. The -1 doesn't matter.

**Example 2**

```
Input:  nums = [5, 9, 6]
Output: 1
```

1 is missing, so it's the answer, whatever larger values appear.

**Example 3**

```
Input:  nums = [4, 1, 2, 7, 2]
Output: 3
```

1 and 2 appear (2 twice), and 3 doesn't.

```array
label: nums
values: 4 1 2 7 2
highlight: 1 2 4
caption: 1 and 2 are present, 3 is not: the answer is 3
```

**Constraints**

- `1 <= len(nums) <= 10^5`
- `-(2^31 - 1) <= nums[i] <= 2^31 - 1`
- O(n) time and O(1) extra space are expected (see above).
