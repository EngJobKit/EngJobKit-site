A binary tree with **distinct** values was walked twice. `inorder` holds its values in in-order
(the left subtree, then the node, then the right subtree) and `postorder` holds them in
post-order (the left subtree, then the right subtree, then the node). Rebuild the tree and
return its root.

The tests write the tree you return in level order: the root, then each level left to right,
with `None` where a child is missing.

**Example 1**

```
Input:  inorder = [1, 3, 4, 6, 8, 10, 14], postorder = [1, 4, 6, 3, 14, 10, 8]
Output: [8, 3, 10, 1, 6, None, 14, None, None, 4]
```

`postorder` ends with the root, 8. In `inorder`, the values before 8 (1, 3, 4, 6) form its left
subtree and the values after it (10, 14) its right subtree. Repeating the split inside each part
gives the rest.

```tree
values: 8 3 10 1 6 null 14 null null 4
caption: in-order 1 3 4 6 8 10 14, post-order 1 4 6 3 14 10 8
```

**Example 2**

```
Input:  inorder = [1, 2, 3], postorder = [3, 2, 1]
Output: [1, None, 2, None, 3]
```

The root, 1, comes first in `inorder`, so it has no left subtree. The same holds for 2 inside the
right subtree: the tree is a chain of right children.

```tree
values: 1 null 2 null 3
caption: each node is the right child of the one above
```

**Example 3**

```
Input:  inorder = [7], postorder = [7]
Output: [7]
```

**Constraints**

- `0 <= inorder.length <= 10^4` and `postorder.length == inorder.length`.
- `-10^4 <= inorder[i], postorder[i] <= 10^4`, and the values are distinct.
- `postorder` holds the same values as `inorder`, and both are traversals of the same tree.
- The tree is at most 1,000 levels deep.
