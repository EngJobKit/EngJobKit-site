A staircase has `len(cost)` stairs, numbered from 0. Each stair charges a fee: when you stand on
stair `i` you pay `cost[i]`, and from there you can climb either one stair or two. You may begin
on stair 0 or on stair 1. The top is the floor just past the last stair, at index `len(cost)`,
and arriving there costs nothing.

Return the smallest total fee that gets you to the top.

**Example 1**

```
Input:  cost = [5, 12, 4]
Output: 9
```

Begin on stair 0 (pay 5), climb two to stair 2 (pay 4), then one more to the top. Beginning on
stair 1 costs 12 on its own.

**Example 2**

```
Input:  cost = [7, 3]
Output: 3
```

Begin on stair 1, pay 3, and climb one to the top. Beginning on stair 0 and jumping two straight
to the top costs 7.

**Example 3**

```
Input:  cost = [2, 50, 3, 3, 40, 1, 1, 60, 2]
Output: 12
```

Stand on stairs 0, 2, 3, 5, 6 and 8: `2 + 3 + 3 + 1 + 1 + 2 = 12`. Every gap is one or two
stairs, and the expensive ones are stepped over.

```array
label: cost
values: 2 50 3 3 40 1 1 60 2 top
highlight: 0 2 3 5 6 8
dim: 1 4 7
caption: pay for the highlighted stairs only; the top (index 9) is free
```

**Constraints**

- `2 <= len(cost) <= 1000`
- `0 <= cost[i] <= 999`
