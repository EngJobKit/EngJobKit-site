Given the `root` of a binary tree, return its values **level by level in zigzag order**: one list
per level, from the root's level down, where the first level reads left to right, the second
right to left, the third left to right again, and so on, alternating.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]
Output: [[8], [10, 3], [1, 6, 14], [13, 7, 4]]
```

The levels from left to right are [8], [3, 10], [1, 6, 14] and [4, 7, 13]. The second and fourth
are read backwards.

```tree
values: 8 3 10 1 6 null 14 null null 4 7 13
highlight: 4 7 13
caption: the fourth level reads right to left: [13, 7, 4]
```

**Example 2**

```
Input:  root = [5, -2, 9, None, 0]
Output: [[5], [9, -2], [0]]
```

```tree
values: 5 -2 9 null 0
highlight: -2 9
caption: the second level, right to left: [9, -2]
```

**Example 3**

```
Input:  root = [6, 2, None, 11, 4]
Output: [[6], [2], [11, 4]]
```

The second level has only one node, so reading it backwards changes nothing. The third level goes
left to right again.

**Constraints**

- The tree has between 0 and 10^4 nodes and is at most 1,000 levels deep.
- `-100 <= Node.val <= 100`
