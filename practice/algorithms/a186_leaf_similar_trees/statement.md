The **leaf sequence** of a binary tree is the list of its leaf values read from left to right. A
leaf is a node with no children.

Given the roots of two binary trees, `root1` and `root2`, return `True` if their leaf sequences
are identical (the same values in the same order) and `False` otherwise. The trees' shapes and
their other values don't matter.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root1 = [5, 2, 9, 4, 7, None, 1], root2 = [8, 4, 3, None, None, 7, 1]
Output: True
```

Both leaf sequences are [4, 7, 1], although the trees have different shapes and roots.

```tree
values: 5 2 9 4 7 null 1
highlight: 4 7 1
caption: root1: leaves 4, 7, 1
---
values: 8 4 3 null null 7 1
highlight: 4 7 1
caption: root2: leaves 4, 7, 1
```

**Example 2**

```
Input:  root1 = [10, 4, 6, 1, 8], root2 = [3, 8, 12, None, None, 1, 6]
Output: False
```

The leaves of `root1` are [1, 8, 6] and those of `root2` are [8, 1, 6]: the same values, in a
different order.

**Example 3**

```
Input:  root1 = [1, 2, None, 3], root2 = [3]
Output: True
```

1 and 2 each have one child, so they are not leaves: the only leaf of `root1` is 3, and a single
node is a leaf.

**Constraints**

- Each tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `0 <= Node.val <= 200`
