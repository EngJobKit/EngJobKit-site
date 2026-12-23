A region has `n` towns, numbered `0` to `n - 1`, joined by `n - 1` **one-way** roads.
`connections[i] = [a, b]` is a road that can only be driven from town `a` to town `b`. If you
ignore the directions, the roads form a tree: there is exactly one route between any two towns.

A festival is coming to town `0`, and every town must be able to drive there. You can reverse the
direction of any road. Return the **smallest number of roads** you must reverse so that every town
can reach town `0`.

**Example 1**

```
Input:  n = 6, connections = [[0, 2], [3, 2], [2, 1], [4, 0], [4, 5]]
Output: 3
```

Town 4 already drives straight to 0, and town 3 drives to 2. But `0 → 2`, `2 → 1` and `4 → 5`
all lead away from town 0, so 2, 1 and 5 can't get there. Reversing those three roads fixes
everything.

```mermaid
flowchart LR
  t0((0)):::accent -->|reverse| t2((2))
  t3((3)) --> t2
  t2 -->|reverse| t1((1))
  t4((4)) --> t0
  t4 -->|reverse| t5((5))
```

**Example 2**

```
Input:  n = 4, connections = [[1, 0], [2, 1], [3, 1]]
Output: 0
```

Towns 2 and 3 drive to 1, and 1 drives to 0. Nothing needs to change.

**Example 3**

```
Input:  n = 3, connections = [[0, 1], [1, 2]]
Output: 2
```

Both roads point away from town 0, so both must be reversed.

**Constraints**

- `2 <= n <= 5 * 10^4`
- `len(connections) == n - 1`
- `connections[i] = [a, b]` with `0 <= a, b < n` and `a != b`.
- Ignoring directions, the roads connect all `n` towns.
