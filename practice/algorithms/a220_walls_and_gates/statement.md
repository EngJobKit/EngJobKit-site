A floor plan is an `m x n` grid `rooms`, where each cell holds one of three values:

- `-1`: a wall,
- `0`: a gate,
- `2147483647` (written `INF` below): an empty room.

Fill each empty room with the number of steps to its **nearest gate**, moving up, down, left or
right through rooms and gates but never through walls. If no gate can be reached from a room,
leave it as `INF`. Walls and gates keep their values.

Change `rooms` in place: the method returns nothing, and the tests compare `rooms` after the
call. (`INF` is the largest 32-bit signed integer, and no distance can come close to it.)

**Example 1**

```
Input:  rooms = [[0,   INF, INF, -1 ],
                 [INF, -1,  INF, INF],
                 [INF, INF, INF, 0  ]]
Output:         [[0, 1,  2, -1],
                 [1, -1, 2, 1 ],
                 [2, 2,  1, 0 ]]
```

Each room takes the distance to whichever gate is closer. The room at `(2, 1)` is three steps
from the top-left gate but only two from the bottom-right one, so it gets 2.

```grid
G 1 2 #
1 # 2 1
2 2 1 G
highlight: 0,0 2,3
dim: 0,3 1,1
caption: G is a gate and # a wall; every room shows its distance
```

**Example 2**

```
Input:  rooms = [[INF, -1,  0  ],
                 [-1,  INF, INF]]
Output:         [[INF, -1, 0],
                 [-1,  2,  1]]
```

The top-left room is boxed in by walls and the grid's edge, so it stays `INF`.

**Example 3**

```
Input:  rooms = [[INF, -1 ],
                 [INF, INF]]
Output:         [[INF, -1 ],
                 [INF, INF]]
```

There is no gate at all, so nothing changes.

**Constraints**

- `m == rooms.length` and `n == rooms[i].length`
- `1 <= m, n <= 100`
- Every `rooms[i][j]` is `-1`, `0` or `2147483647`.
