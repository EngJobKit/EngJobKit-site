Given two integer arrays `nums1` and `nums2`, return a list `answer` of two lists:

- `answer[0]`: the distinct values of `nums1` that don't appear anywhere in `nums2`;
- `answer[1]`: the distinct values of `nums2` that don't appear anywhere in `nums1`.

Each value appears at most once in its list, even if it is repeated in the input. The values
inside each list can be in any order, but the two lists must come in this order: `nums1`'s list
first.

**Example 1**

```
Input:  nums1 = [1, 2, 3, 4], nums2 = [3, 4, 5]
Output: [[1, 2], [5]]
```

3 and 4 are in both arrays. 1 and 2 are only in `nums1`, and 5 is only in `nums2`.

```array
label: nums1
values: 1 2 3 4
highlight: 0 1
---
label: nums2
values: 3 4 5
highlight: 2
caption: the highlighted values are missing from the other array
```

**Example 2**

```
Input:  nums1 = [7, 7, 8, 9], nums2 = [8, 8, 9, 10, 10]
Output: [[7], [10]]
```

7 appears twice in `nums1` and 10 twice in `nums2`, but each is listed once. `[[7], [10]]` is the
only right answer here; for Example 1, `[[2, 1], [5]]` would be right too.

**Example 3**

```
Input:  nums1 = [0, -1], nums2 = [-1, 0, 0]
Output: [[], []]
```

Both arrays hold the same values, so neither list has anything in it.

**Constraints**

- `1 <= len(nums1), len(nums2) <= 1000`
- `-1000 <= nums1[i], nums2[i] <= 1000`
