Given the `root` of a binary tree, return `True` if the tree is **symmetric**: if it looks the
same in a mirror, reflected in a vertical line through the root. Both the shape and the values
must match their reflections. An empty tree is symmetric.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [5, 8, 8, None, 4, 4]
Output: True
```

The left 8 has a right child 4, and the right 8 has a left child 4: in the mirror, each 4 lands
exactly on the other.

```tree
values: 5 8 8 null 4 4
caption: the two halves are mirror images, gaps included
```

**Example 2**

```
Input:  root = [5, 8, 8, None, 4, None, 4]
Output: False
```

The same values, but both 4s are right children. Reflected, the left one would become a left
child.

```tree
values: 5 8 8 null 4 null 4
highlight: 4
caption: both 4s are on the right of their parents
```

**Example 3**

```
Input:  root = [6, 2, 2, 1, 3, 1, 3]
Output: False
```

The shape is symmetric, but the bottom row reads 1, 3, 1, 3. A mirror image would read 1, 3, 3,
1.

**Constraints**

- The tree has between 0 and 10^4 nodes and is at most 1,000 levels deep.
- `-100 <= Node.val <= 100`
