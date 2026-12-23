Given the `root` of a binary tree and two values `p` and `q` that are both in it, return the
value of their **lowest common ancestor**: the deepest node that has both `p` and `q` in its
subtree. A node counts as part of its own subtree, so if `q` sits below `p`, the answer is `p`.

Every value in the tree is different, so a value names exactly one node. (The usual version of
this problem passes the two nodes and returns a node; here the tests pass and expect their values
instead.)

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [7, 3, 9, 5, 1, 4, 8, None, None, 2, 6], p = 5, q = 6
Output: 3
```

5 is in the left subtree of 3 and 6 is in its right subtree, so 3 is the deepest node with both
below it. 7 also has both below it, but it is higher up.

```tree
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 3 5 6
caption: the paths from 3 down to 5 and to 6 split at 3
```

**Example 2**

```
Input:  root = [7, 3, 9, 5, 1, 4, 8, None, None, 2, 6], p = 1, q = 2
Output: 1
```

2 is a child of 1, and 1 counts as its own ancestor.

```tree
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 1 2
caption: q = 2 is in the subtree of p = 1, so the answer is 1
```

**Example 3**

```
Input:  root = [40, 25, 31, None, 16], p = 16, q = 31
Output: 40
```

16 is under the root's left child and 31 is its right child: only the root has both below it.

```tree
values: 40 25 31 null 16
highlight: 40 16 31
caption: the paths split at the root
```

**Constraints**

- The tree has between 2 and 10^4 nodes and is at most 1,000 levels deep.
- `-10^9 <= Node.val <= 10^9`, and all the values are different.
- `p != q`, and both are values of nodes in the tree.
