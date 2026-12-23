You are given two arrays of integers, `nums1` of length `m` and `nums2` of length `n`, each sorted
in non-decreasing order. Return the **median** of all `m + n` values taken together.

The median of an odd number of values is the middle one once they are sorted. For an even number
it is the average of the two middle ones. Answers within `10^-5` of the exact median are accepted.

Your algorithm must run in O(log(m + n)) time.

**Example 1**

```
Input:  nums1 = [2, 6, 9], nums2 = [4, 11]
Output: 6.0
```

```array
label: merged
values: 2 4 6 9 11
highlight: 2
caption: together, sorted: five values, and the middle one is 6
```

**Example 2**

```
Input:  nums1 = [1, 5], nums2 = [4, 8]
Output: 4.5
```

Together the values are `[1, 4, 5, 8]`. There are four, so the median is the average of the two
middle ones: (4 + 5) / 2 = 4.5.

**Example 3**

```
Input:  nums1 = [], nums2 = [3, 7]
Output: 5.0
```

One array can be empty. The median of `[3, 7]` is (3 + 7) / 2 = 5.0.

**Constraints**

- `0 <= m, n <= 1000`
- `1 <= m + n <= 2000`
- `-10^6 <= nums1[i], nums2[i] <= 10^6`
- `nums1` and `nums2` are sorted in non-decreasing order.
