You are given two integer arrays `nums1` and `nums2`, each sorted in non-decreasing order, and an
integer `k`.

A pair `[u, v]` takes one value `u` from `nums1` and one value `v` from `nums2`. Pairs are made
from positions, so if a value appears twice in `nums1`, it makes two different pairs with each
value of `nums2`.

Return the `k` pairs with the smallest sums `u + v`, in any order. When several pairs tie for the
last places, any of them may be returned, as long as the sums of your `k` pairs are the `k`
smallest sums.

**Example 1**

```
Input:  nums1 = [1, 4, 9], nums2 = [2, 3, 8], k = 4
Output: [[1, 2], [1, 3], [4, 2], [4, 3]]
```

The sums are 3, 4, 6 and 7. Every other pair sums to 9 or more.

```grid
collabels: 2 3 8
rowlabels: 1 4 9
3 4 9
6 7 12
11 12 17
highlight: 0,0 0,1 1,0 1,1
caption: Example 1: the cell in row u, column v holds u + v; the 4 smallest are marked
```

**Example 2**

```
Input:  nums1 = [0, 0, 5], nums2 = [1, 6], k = 3
Output: [[0, 1], [0, 1], [0, 6]]
```

Each 0 pairs with the 1, giving two pairs with sum 1. Three pairs tie for third place with sum 6:
`[0, 6]` (twice) and `[5, 1]`. Ending with `[5, 1]` instead is also accepted.

**Example 3**

```
Input:  nums1 = [-3], nums2 = [-2, 5], k = 2
Output: [[-3, -2], [-3, 5]]
```

Here `k` is the total number of pairs, so every pair is returned.

**Constraints**

- `1 <= len(nums1), len(nums2) <= 10^5`
- `-10^9 <= nums1[i], nums2[i] <= 10^9`
- `nums1` and `nums2` are sorted in non-decreasing order.
- `1 <= k <= 10^4`, and `k <= len(nums1) * len(nums2)`
