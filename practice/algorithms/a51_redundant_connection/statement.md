An office network joins `n` computers, numbered 1 to `n`, with cables. It was planned as a tree:
every computer can reach every other, and there are no loops. Then somebody plugged in one cable
too many, between two computers that weren't directly joined.

`edges` lists all the cables, including the extra one, in no particular order. `edges[i] = [a, b]`
is a cable between computers `a` and `b`; signals travel both ways.

Find a cable you can unplug so that the network is a tree again: still connected, with no loops.
If several cables would do, return the one that comes last in `edges`, written as it is there
(`[4, 3]`, not `[3, 4]`).

**Example 1**

```
Input:  edges = [[3, 1], [2, 5], [1, 4], [5, 1], [4, 3], [2, 6]]
Output: [4, 3]
```

```mermaid
flowchart LR
  n3((3)):::warn --- n1((1)):::warn
  n1 --- n4((4)):::warn
  n4 --- n3
  n1 --- n5((5))
  n5 --- n2((2))
  n2 --- n6((6))
```

Computers 1, 3 and 4 form a loop, so unplugging any one of its three cables works. Of the three,
`[4, 3]` comes last in the list. The cable `[2, 6]` comes later still, but computer 6 would be cut
off without it.

**Example 2**

```
Input:  edges = [[1, 2], [3, 4], [2, 3], [4, 1]]
Output: [4, 1]
```

All four cables are on the loop 1, 2, 3, 4, so the answer is the last one.

**Example 3**

```
Input:  edges = [[2, 1], [1, 3], [3, 2], [3, 4], [4, 5]]
Output: [3, 2]
```

The last two cables aren't on a loop: each is the only way to reach a computer.

**Constraints**

- `n == len(edges)`
- `3 <= n <= 10^4`
- `1 <= a, b <= n` and `a != b`
- No two cables join the same pair of computers.
- The network is connected.
