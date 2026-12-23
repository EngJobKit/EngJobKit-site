Find every set of exactly `k` different digits, chosen from 1 to 9, that adds up to `n`. Each
digit may appear at most once in a set.

Return the sets as lists, in any order, with the digits inside each one in any order. Each set
may appear only once: `[1, 9]` and `[9, 1]` are the same set. If no set works, return an empty
list.

**Example 1**

```
Input:  k = 2, n = 10
Output: [[1, 9], [2, 8], [3, 7], [4, 6]]
```

`[5, 5]` would also add up to 10, but it uses the digit 5 twice.

**Example 2**

```
Input:  k = 4, n = 11
Output: [[1, 2, 3, 5]]
```

The four smallest digits add up to 10. The only way to reach 11 is to raise the 4 to a 5.

**Example 3**

```
Input:  k = 3, n = 30
Output: []
```

The three largest digits, 7 + 8 + 9, add up to only 24.

**Constraints**

- `2 <= k <= 9`
- `1 <= n <= 60`
