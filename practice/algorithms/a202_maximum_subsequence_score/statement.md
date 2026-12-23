You are given two integer arrays `nums1` and `nums2` of the same length `n`, and an integer `k`.

Choose exactly `k` different indices. Their **score** is the sum of the chosen `nums1` values
multiplied by the smallest of the chosen `nums2` values:

```
score = (nums1[i1] + nums1[i2] + ... + nums1[ik]) * min(nums2[i1], nums2[i2], ..., nums2[ik])
```

Return the largest score you can get. (The chosen indices don't have to be next to each other;
think of them as a subsequence.)

**Example 1**

```
Input:  nums1 = [2, 1, 4, 3], nums2 = [3, 5, 1, 4], k = 2
Output: 16
```

Choosing indices 1 and 3 gives `(1 + 3) * min(5, 4) = 16`. The pair with the largest `nums1` sum,
indices 2 and 3, scores only `(4 + 3) * min(1, 4) = 7`.

```array
label: nums1
values: 2 1 4 3
highlight: 1 3
---
label: nums2
values: 3 5 1 4
highlight: 1 3
caption: indices 1 and 3: sum 1 + 3 = 4, smallest nums2 value 4, score 16
```

**Example 2**

```
Input:  nums1 = [5, 5, 5], nums2 = [2, 7, 3], k = 1
Output: 35
```

With one index, the score is `nums1[i] * nums2[i]`, largest at index 1: `5 * 7 = 35`.

**Example 3**

```
Input:  nums1 = [0, 6, 2, 9], nums2 = [8, 1, 6, 2], k = 3
Output: 22
```

Indices 0, 2 and 3 give `(0 + 2 + 9) * 2 = 22`. Taking the three largest `nums1` values (indices
1, 2, 3) gives `17 * 1 = 17`: index 1's small `nums2` value drags the minimum down.

**Constraints**

- `n == len(nums1) == len(nums2)`, and `1 <= n <= 10^5`
- `0 <= nums1[i], nums2[i] <= 10^5`
- `1 <= k <= n`
- The answer can exceed 32 bits (up to about 10^15): Java and C++ return a 64-bit `long`.
