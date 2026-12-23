You are given an array `arr` sorted in ascending order, and two integers `k` and `x`. Return the
`k` elements of `arr` that are closest to `x`, sorted in ascending order.

Element `a` is closer to `x` than element `b` if `|a - x| < |b - x|`, or if `|a - x| == |b - x|`
and `a < b`: ties go to the smaller value.

**Example 1**

```
Input:  arr = [1, 3, 5, 8, 9, 12], k = 3, x = 7
Output: [5, 8, 9]
```

The distances to 7 are 6, 4, 2, 1, 2 and 5. The three smallest belong to 8 (1), then 5 and 9
(2 each).

```array
label: arr
values: 1 3 5 8 9 12
highlight: 2..4
caption: 8, then 5 and 9, are the closest to x = 7
```

**Example 2**

```
Input:  arr = [2, 4, 6, 8], k = 2, x = 20
Output: [6, 8]
```

`x` doesn't have to be in `arr`, or even within its range. Everything is below 20, so the two
largest values are the closest.

**Example 3**

```
Input:  arr = [10, 20, 30, 40], k = 1, x = 25
Output: [20]
```

20 and 30 are both 5 away from 25. The tie goes to the smaller value.

**Constraints**

- `1 <= k <= len(arr) <= 10^4`
- `arr` is sorted in ascending order and may contain duplicates.
- `-10^4 <= arr[i], x <= 10^4`

**Follow-up:** can you do it in O(log n + k) time?
