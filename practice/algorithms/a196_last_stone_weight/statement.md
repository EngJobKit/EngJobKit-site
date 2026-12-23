You have a pile of stones, and `stones[i]` is the weight of stone `i`. Each turn, pick up the two
heaviest stones in the pile, with weights `x <= y`, and smash them together:

- if `x == y`, both stones are destroyed;
- if `x < y`, the lighter stone is destroyed and the heavier one goes back on the pile with weight
  `y - x`.

Keep going until at most one stone is left. Return the weight of that last stone, or `0` if no
stones are left.

**Example 1**

```
Input:  stones = [3, 8, 4, 1, 5]
Output: 1
```

Smash 8 and 5 into a stone of 3. The pile is now 3, 4, 1, 3: smash 4 and 3 into 1. Then 3 and 1
make 2, and 2 and 1 make 1, the last stone.

```array
label: pile
values: 3 8 4 1 5
highlight: 1 4
caption: the two heaviest are 8 and 5: they leave a stone of 8 - 5 = 3
---
label: pile
values: 3 4 1 3
highlight: 0 1
caption: 4 and one of the 3s leave a stone of 1
---
label: pile
values: 1 3 1
highlight: 1 2
caption: 3 and 1 leave 2
---
label: pile
values: 1 2
highlight: 0 1
caption: 2 and 1 leave 1: one stone remains
```

**Example 2**

```
Input:  stones = [10, 4, 4, 2]
Output: 0
```

10 and 4 leave 6; 6 and 4 leave 2; the two 2s destroy each other, and nothing is left.

**Example 3**

```
Input:  stones = [9]
Output: 9
```

A single stone is never smashed.

**Constraints**

- `1 <= len(stones) <= 3 * 10^4`
- `1 <= stones[i] <= 1000`
