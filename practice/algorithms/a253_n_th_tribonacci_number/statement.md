The Tribonacci numbers begin with `T(0) = 0`, `T(1) = 1` and `T(2) = 1`. Every later number is the
sum of the three numbers before it: `T(k) = T(k - 1) + T(k - 2) + T(k - 3)` for `k >= 3`.

Given `n`, return `T(n)`.

**Example 1**

```
Input:  n = 5
Output: 7
```

The sequence goes 0, 1, 1, 2, 4, 7: `T(5) = 4 + 2 + 1 = 7`.

```array
label: T
values: 0 1 1 2 4 7
highlight: 5
dim: 0 1
caption: each number is the sum of the three before it: 7 = 1 + 2 + 4
```

**Example 2**

```
Input:  n = 0
Output: 0
```

`T(0)` is one of the three starting values.

**Example 3**

```
Input:  n = 10
Output: 149
```

Continuing: 13, 24, 44, 81, 149.

**Constraints**

- `0 <= n <= 37` (the answer fits in a 32-bit signed integer)
