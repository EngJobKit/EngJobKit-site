Given the `root` of a **complete** binary tree, return how many nodes it has.

In a complete binary tree every level is full except possibly the last one, and the nodes of the
last level sit as far to the left as they can, with no gaps between them. An empty tree is
complete and has 0 nodes.

Counting every node one by one takes O(n) time. Find a way that takes **less than O(n)**.

Trees are written in level order: the root, then each level left to right. A complete tree has no
gaps, so its list has no `None` in it.

**Example 1**

```
Input:  root = [5, 8, 2, 7, 1, 4, 9, 3]
Output: 8
```

The first three levels are full (1 + 2 + 4 = 7 nodes), and the last level has one node, 3, in its
leftmost position.

```tree
values: 5 8 2 7 1 4 9 3
highlight: 3
caption: three full levels, then one node on the last level: 8 nodes
```

**Example 2**

```
Input:  root = [6, 3, 9, 1, 4, 2, 7]
Output: 7
```

Every level is full, so this complete tree is also **perfect**.

```tree
values: 6 3 9 1 4 2 7
caption: a perfect tree of 3 levels: 1 + 2 + 4 = 7 nodes
```

**Example 3**

```
Input:  root = [14, 9, 21, 3, 11, 18, 6, 1, 12, 7, 16, 4]
Output: 12
```

The last level has room for 8 nodes and holds 5 of them, packed to the left: 7 + 5 = 12.

```tree
values: 14 9 21 3 11 18 6 1 12 7 16 4
highlight: 1 12 7 16 4
caption: 5 of the 8 places on the last level are filled, from the left
```

**Constraints**

- The tree has between 0 and 5 * 10^4 nodes.
- `0 <= Node.val <= 5 * 10^4`
- The tree is complete.
