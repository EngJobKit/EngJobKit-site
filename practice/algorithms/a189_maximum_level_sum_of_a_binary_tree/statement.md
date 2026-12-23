Given the `root` of a binary tree, add up the values on each level and return the number of the
level with the **largest sum**. The root is on level 1, its children on level 2, and so on. If
several levels share the largest sum, return the smallest level number among them.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [4, -2, 9, 7, 1, None, -3]
Output: 2
```

Level 1 sums to 4, level 2 to -2 + 9 = 7, and level 3 to 7 + 1 + (-3) = 5.

```tree
values: 4 -2 9 7 1 null -3
highlight: -2 9
caption: level 2 has the largest sum, 7
```

**Example 2**

```
Input:  root = [1, 4, -1, 2, 1]
Output: 2
```

The sums are 1, 3 and 3. Levels 2 and 3 tie, so the smaller number, 2, is the answer.

**Example 3**

```
Input:  root = [-5, -8, -6, None, -1]
Output: 3
```

The sums are -5, -14 and -1. Every level is negative, and the deepest one, with a single node,
is the least negative.

```tree
values: -5 -8 -6 null -1
highlight: -1
caption: level 3 sums to -1, the largest of -5, -14 and -1
```

**Constraints**

- The tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `-10^5 <= Node.val <= 10^5`
