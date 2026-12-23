A binary tree with **distinct** values was walked twice. `preorder` holds its values in
pre-order (a node, then its left subtree, then its right subtree) and `inorder` holds them in
in-order (the left subtree, then the node, then the right subtree). Rebuild the tree and return
its root.

The tests write the tree you return in level order: the root, then each level left to right,
with `None` where a child is missing.

**Example 1**

```
Input:  preorder = [5, 2, 1, 4, 9, 11, 10], inorder = [1, 2, 4, 5, 9, 10, 11]
Output: [5, 2, 9, 1, 4, None, 11, None, None, None, None, 10]
```

`preorder` starts with the root, 5. In `inorder`, the values before 5 (1, 2, 4) form its left
subtree and the values after it (9, 10, 11) its right subtree. The same split, repeated inside
each part, gives the rest of the tree.

```tree
values: 5 2 9 1 4 null 11 null null null null 10
caption: pre-order 5 2 1 4 9 11 10, in-order 1 2 4 5 9 10 11
```

**Example 2**

```
Input:  preorder = [1, 2, 3], inorder = [2, 3, 1]
Output: [1, 2, None, None, 3]
```

1 is last in `inorder`, so everything else is in its left subtree. Inside that subtree 2 comes
first in `inorder`, so 3 is 2's right child. With `inorder = [1, 2, 3]` the same `preorder` would
be a chain of right children instead: one traversal alone does not pin the tree down.

```tree
values: 1 2 null null 3
caption: 3 is the right child of 2
```

**Example 3**

```
Input:  preorder = [-6], inorder = [-6]
Output: [-6]
```

**Constraints**

- `0 <= preorder.length <= 10^4` and `inorder.length == preorder.length`.
- `-10^4 <= preorder[i], inorder[i] <= 10^4`, and the values are distinct.
- `inorder` holds the same values as `preorder`, and both are traversals of the same tree.
- The tree is at most 1,000 levels deep.
