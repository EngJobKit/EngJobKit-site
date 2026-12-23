Given the `root` of a binary tree, return its **maximum width**: the largest width of any of its
levels.

A level's width is measured as if the tree were complete. Count the positions from the level's
leftmost node to its rightmost node, including the positions in between where a node is missing
(a position exists wherever a node could hang if every node above had both children). Positions
outside the two end nodes don't count.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [1, 2, 3, 4, None, None, 5]
Output: 4
```

On the third level, 4 is in the first of the four possible positions and 5 in the last. The two
empty positions between them count, so the width is 4.

```tree
values: 1 2 3 4 null null 5
highlight: 4 5
caption: 4 and 5 are the ends of a level 4 positions wide
```

**Example 2**

```
Input:  root = [1, 2, 3, None, 4, 5]
Output: 2
```

On the third level, 4 is in the second position and 5 in the third. The empty first and fourth
positions lie outside the ends, so they don't count. The second level also has width 2.

**Example 3**

```
Input:  root = [1, 2, 3, 4, None, None, 5, 6, None, None, 7]
Output: 8
```

Each level below the root has only two nodes, but they drift apart: on the fourth level, 6 is in
the first of 8 positions and 7 in the last.

```tree
values: 1 2 3 4 null null 5 6 null null 7
highlight: 6 7
caption: two nodes, eight positions from one to the other
```

**Constraints**

- The tree has between 1 and 3,000 nodes and is at most 1,000 levels deep.
- `-100 <= Node.val <= 100`
- The answer fits in a 32-bit signed integer: it is at most 2^31 - 1.
