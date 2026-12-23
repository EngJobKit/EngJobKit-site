A row of asteroids flies along a straight line. `asteroids[i]` describes the `i`-th asteroid from
the left: its absolute value is its size, and its sign is its direction, positive for moving
right and negative for moving left. All the asteroids move at the same speed.

When two asteroids meet, the smaller one explodes. If they are the same size, both explode.
Asteroids moving in the same direction never meet.

Return the asteroids that are left once no more collisions can happen, in their order from left
to right.

**Example 1**

```
Input:  asteroids = [3, 9, -4, 2]
Output: [3, 9, 2]
```

The `-4` moves left into the `9` and explodes. The `3` and `9` move right behind each other, and
the `2` moves right away from everything.

**Example 2**

```
Input:  asteroids = [6, -6, -1]
Output: [-1]
```

`6` and `-6` are the same size, so both explode. The `-1` then has nothing moving toward it.

**Example 3**

```
Input:  asteroids = [-3, 2, 5, -8, 4]
Output: [-3, -8, 4]
```

The `-8` destroys the `5` and then the `2`. It follows the `-3` to the left without ever reaching
it, and the `4` moves away to the right.

```array
label: asteroids
values: -3 2 5 -8 4
highlight: 0 3 4
dim: 1 2
caption: -8 meets 5, then 2, and is bigger than both
```

**Constraints**

- `1 <= len(asteroids) <= 10^5`
- `-1000 <= asteroids[i] <= 1000`
- `asteroids[i] != 0`
