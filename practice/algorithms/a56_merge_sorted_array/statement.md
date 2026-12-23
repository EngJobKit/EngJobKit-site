You are given two integer arrays, `nums1` and `nums2`, each sorted in non-decreasing order, and
two counts `m` and `n`. The first `m` slots of `nums1` hold its values; it has `n` more slots at
the end, set to `0`, that are only there to make room. `nums2` holds `n` values.

Merge `nums2` into `nums1` so that `nums1` holds all `m + n` values in non-decreasing order. Change
`nums1` in place: the method returns nothing, and the test reads `nums1` afterwards.

**Example 1**

```
Input:  nums1 = [2, 5, 8, 0, 0], m = 3, nums2 = [3, 9], n = 2
Output: [2, 3, 5, 8, 9]
```

The values to merge are `[2, 5, 8]` and `[3, 9]`. The two zeros at the end of `nums1` are empty
slots, not values.

```array
label: nums1
values: 2 5 8 _ _
dim: 3 4
caption: m = 3 values, then n = 2 free slots
---
label: nums2
values: 3 9
---
label: nums1
values: 2 3 5 8 9
highlight: 1 4
caption: after the merge: nums2's values (highlighted) slot in between
```

**Example 2**

```
Input:  nums1 = [4, 0, 0, 0], m = 1, nums2 = [1, 2, 6], n = 3
Output: [1, 2, 4, 6]
```

The 4 has to move from the front of `nums1` to index 2.

**Example 3**

```
Input:  nums1 = [0], m = 0, nums2 = [7], n = 1
Output: [7]
```

`m` is 0, so the 0 in `nums1` is a free slot, not a value.

**Constraints**

- `len(nums1) == m + n` and `len(nums2) == n`
- `0 <= m, n <= 10^4` and `1 <= m + n`
- `-10^9 <= nums1[i], nums2[j] <= 10^9`
- The first `m` values of `nums1`, and all of `nums2`, are sorted in non-decreasing order.

**Follow-up:** copying `nums2` in and sorting takes O((m + n) log(m + n)) time. Can you merge in
O(m + n) time using no extra array?
