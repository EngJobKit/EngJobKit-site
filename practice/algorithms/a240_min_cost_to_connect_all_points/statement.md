`points[i] = [x, y]` gives the position of point `i` on a grid. Joining two points with a cable
costs their **Manhattan distance**: `|x1 - x2| + |y1 - y2|`.

Return the smallest total cost of cables that connects all the points, so that every point can
reach every other point through the cables.

**Example 1**

```
Input:  points = [[1, 1], [4, 2], [1, 5], [6, 6]]
Output: 14
```

Call the points A, B, C and D. A-B and A-C cost 4 each. D's cheapest link is to B or to C, both
6. Total 4 + 4 + 6 = 14. No set of cables that connects all four is cheaper.

```mermaid
flowchart LR
  A(("A (1,1)")):::accent ---|4| B(("B (4,2)"))
  A ---|4| C(("C (1,5)"))
  B ---|6| D(("D (6,6)"))
  A -.-|10| D
  B -.-|6| C
  C -.-|6| D
```

Solid lines are one cheapest set of cables. C-D would do instead of B-D, at the same cost.

**Example 2**

```
Input:  points = [[-3, 2], [0, 2], [4, 2], [5, 2]]
Output: 8
```

The points lie on one line, so joining each to the next costs 3 + 4 + 1.

**Example 3**

```
Input:  points = [[5, 5]]
Output: 0
```

A single point needs no cable.

**Constraints**

- `1 <= len(points) <= 1000`
- `-10^6 <= x, y <= 10^6`
- No two points are at the same position.
