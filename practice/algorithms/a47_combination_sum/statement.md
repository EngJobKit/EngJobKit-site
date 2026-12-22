You are given a list `candidates` of distinct positive integers and a positive integer `target`.
Return every combination of candidates that adds up to exactly `target`.

You may use the same candidate as many times as you like. Two combinations are the same if they
use each candidate the same number of times, whatever the order, and each combination may appear
only once in your answer. So `[3, 4, 5]` and `[5, 3, 4]` are one combination.

Return the combinations in any order, and the numbers inside each one in any order. If nothing
adds up to `target`, return an empty list.

**Example 1**

```
Input:  candidates = [3, 4, 5], target = 12
Output: [[3, 3, 3, 3], [3, 4, 5], [4, 4, 4]]
```

Four 3s, one of each candidate, or three 4s: no other selection adds up to 12.

**Example 2**

```
Input:  candidates = [9, 2, 5], target = 9
Output: [[9], [2, 2, 5]]
```

A single candidate can be a combination on its own. The candidates aren't always sorted.

**Example 3**

```
Input:  candidates = [6, 4], target = 7
Output: []
```

One 6 leaves 1 to fill and one 4 leaves 3, and nothing fits either gap.

**Constraints**

- `1 <= len(candidates) <= 30`
- `1 <= candidates[i] <= 100`
- `1 <= target <= 100`
- The candidates are all different.
- No test has more than 2,000 combinations in its answer.
