You are given a list `candidates` of positive integers, which may contain repeated values, and a
positive integer `target`. Return every combination of candidates that adds up to exactly
`target`, using each element of `candidates` at most once.

A value that appears twice in `candidates` may appear twice in a combination; a value that
appears once may not. Two combinations are the same if they hold the same values the same number
of times, whatever the order, and each combination may appear only once in your answer. So with
two 1s in `candidates`, `[1, 5]` is one combination, not two.

Return the combinations in any order, and the numbers inside each one in any order. If nothing
adds up to `target`, return an empty list.

**Example 1**

```
Input:  candidates = [4, 1, 3, 2, 1, 5], target = 6
Output: [[1, 1, 4], [1, 2, 3], [1, 5], [2, 4]]
```

The two 1s can be used together, in `[1, 1, 4]`. Either of them makes `[1, 5]` with the 5, but
that is one combination, listed once.

**Example 2**

```
Input:  candidates = [3, 3, 3, 3], target = 6
Output: [[3, 3]]
```

There are six ways to pick two of the four 3s, and all six give the same combination.

**Example 3**

```
Input:  candidates = [2, 5, 8], target = 4
Output: []
```

Two 2s would do, but there is only one 2 and it can't be used twice.

**Constraints**

- `1 <= len(candidates) <= 100`
- `1 <= candidates[i] <= 50`
- `1 <= target <= 30`
- No test has more than 2,000 combinations in its answer.
