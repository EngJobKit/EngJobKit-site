Balloons are taped to a wall, and you only care about their horizontal extent: balloon `i` spans
the x-coordinates from `points[i][0]` to `points[i][1]`, ends included. An arrow shot straight up
from position `x` bursts every balloon with `points[i][0] <= x <= points[i][1]`, and keeps going
after each one it bursts.

Return the fewest arrows that burst every balloon.

**Example 1**

```
Input:  points = [[1, 4], [3, 7], [6, 9], [8, 12]]
Output: 2
```

An arrow at `x = 4` (anywhere from 3 to 4 works) bursts `[1, 4]` and `[3, 7]`, and one at `x = 9`
bursts `[6, 9]` and `[8, 12]`. One arrow can't do it, since `[1, 4]` and `[8, 12]` don't overlap.

```intervals
balloons: [1,4] [3,7] [6,9] [8,12]
caption: arrows at 4 and at 9 burst two balloons each
```

**Example 2**

```
Input:  points = [[-3, -1], [4, 5], [0, 2]]
Output: 3
```

No two balloons overlap, so each needs its own arrow.

**Example 3**

```
Input:  points = [[2, 5], [5, 8], [8, 10]]
Output: 2
```

Balloons that only touch can share an arrow: one at `x = 5` bursts the first two, and one at
`x = 8` or later bursts the last.

**Constraints**

- `1 <= len(points) <= 10^5`
- `-2^31 < points[i][0] < points[i][1] <= 2^31 - 1`
