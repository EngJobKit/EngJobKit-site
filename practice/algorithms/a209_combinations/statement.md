You are given two integers `n` and `k`. Return every way to choose `k` different numbers from
`1` to `n`.

A combination has no order, so `[2, 5]` and `[5, 2]` are the same combination and only one of
them may appear in your answer. Return the combinations in any order, and the numbers inside each
one in any order.

**Example 1**

```
Input:  n = 4, k = 3
Output: [[1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 4]]
```

Choosing three of the four numbers is the same as choosing the one to leave out, so there are
four combinations.

```grid
collabels: 1 2 3 4
rowlabels: [1,2,3] [1,2,4] [1,3,4] [2,3,4]
1 2 3 _
1 2 _ 4
1 _ 3 4
_ 2 3 4
caption: each combination of 3 from 1..4 leaves one number out
```

**Example 2**

```
Input:  n = 5, k = 1
Output: [[1], [2], [3], [4], [5]]
```

**Example 3**

```
Input:  n = 3, k = 3
Output: [[1, 2, 3]]
```

Taking all the numbers can be done in one way only.

**Constraints**

- `1 <= n <= 24`
- `1 <= k <= n`
- No test has more than 1,200 combinations in its answer.
