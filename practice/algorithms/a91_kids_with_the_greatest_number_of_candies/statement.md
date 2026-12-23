A group of kids each hold some candies: kid `i` holds `candies[i]`. You also have `extraCandies`
spare candies, and you imagine giving **all** of them to one kid at a time, leaving everyone else
as they are.

Return a list of booleans, one per kid: `True` if that kid, with the extra candies added, would
hold at least as many candies as every other kid, and `False` otherwise. A tie for the most
counts as the most.

**Example 1**

```
Input:  candies = [4, 2, 5, 1, 3], extraCandies = 2
Output: [True, False, True, False, True]
```

The most anyone holds is 5. Kid 0 would reach 6 and kid 4 would reach 5, a tie. Kid 1 would only
reach 4 and kid 3 only 3.

```array
label: candies
values: 4 2 5 1 3
highlight: 0 2 4
caption: 5 - 2 = 3: kids holding at least 3 can reach the top
```

**Example 2**

```
Input:  candies = [6, 6, 1], extraCandies = 4
Output: [True, True, False]
```

Both kids holding 6 already share the top. The last kid would reach 5, still short of 6.

**Example 3**

```
Input:  candies = [3, 8, 2, 7], extraCandies = 1
Output: [False, True, False, True]
```

Kid 3 reaches 8 and ties with kid 1.

**Constraints**

- `1 <= len(candies) <= 2 × 10^4`
- `1 <= candies[i] <= 100`
- `1 <= extraCandies <= 50`
