Children stand in a row, and `ratings[i]` is the rating of child `i`. You hand out candy under two
rules:

- Every child gets at least one candy.
- A child whose rating is **higher** than a neighbor's gets more candy than that neighbor.

Neighbors with **equal** ratings don't constrain each other: either may get more. Return the
fewest candies you need in total.

**Example 1**

```
Input:  ratings = [2, 4, 3, 1]
Output: 7
```

Give out `[1, 3, 2, 1]`. Child 3 has the lowest rating and gets 1, child 2 beats child 3 and gets
2, and child 1 beats both of its neighbors, so it needs more than child 2's 2.

```array
label: ratings
values: 2 4 3 1
---
label: candy
values: 1 3 2 1
highlight: 1
caption: child 1 must beat both neighbors: more than 1 and more than 2
```

**Example 2**

```
Input:  ratings = [3, 3, 3]
Output: 3
```

Equal ratings ask for nothing, so one candy each is enough.

**Example 3**

```
Input:  ratings = [1, 3, 5, 5, 2]
Output: 9
```

Give out `[1, 2, 3, 2, 1]`. The two 5s get different amounts, which is allowed: each only has to
beat its lower neighbor.

**Constraints**

- `1 <= len(ratings) <= 2 * 10^4`
- `0 <= ratings[i] <= 2 * 10^4`
