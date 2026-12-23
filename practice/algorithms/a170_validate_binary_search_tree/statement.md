Given the `root` of a binary tree, return `True` if it is a valid **binary search tree** (BST):
at every node, **every** value in the left subtree is strictly smaller than the node's value, and
every value in the right subtree is strictly larger. Equal values are not allowed anywhere in
the order.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

**Example 1**

```
Input:  root = [6, 2, 9, 1, 4, 7, 12]
Output: True
```

Everything left of 6 is smaller (1, 2, 4), everything right of it is larger (7, 9, 12), and the
same holds at 2 and at 9.

```tree
values: 6 2 9 1 4 7 12
caption: a valid BST: read left to right, the values climb 1, 2, 4, 6, 7, 9, 12
```

**Example 2**

```
Input:  root = [6, 2, 9, 1, 7]
Output: False
```

7 is larger than its parent 2, so it may be 2's right child, but it is also in the left subtree
of 6, where every value must be smaller than 6.

```tree
values: 6 2 9 1 7
highlight: 6 7
caption: 7 is in 6's left subtree but larger than 6
```

**Example 3**

```
Input:  root = [7, 3, 10, None, None, 7]
Output: False
```

The 7 under 10 is in the root's right subtree, so it must be larger than 7. Equal is not enough.

**Constraints**

- The tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `-2^31 <= Node.val <= 2^31 - 1`
