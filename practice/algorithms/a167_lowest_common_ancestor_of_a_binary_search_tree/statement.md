You are given the `root` of a **binary search tree** (BST): at every node, all values in the left
subtree are smaller than the node's value and all values in the right subtree are larger. All
values are distinct. Given two values `p` and `q` that are both in the tree, return the value of
their **lowest common ancestor**: the deepest node that has both of them in its subtree. A node
counts as being in its own subtree, so it can be the ancestor of itself.

The usual version of this problem passes the two nodes and returns a node. Here the tests pass
the two values and expect the ancestor's value; since values are distinct, a value names exactly
one node.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

```tree
values: 17 9 26 3 12 21 31 null null 10 15
caption: the tree used by the examples
```

**Example 1**

```
Input:  root = [17, 9, 26, 3, 12, 21, 31, None, None, 10, 15], p = 10, q = 15
Output: 12
```

10 and 15 are the two children of 12.

**Example 2**

```
Input:  root = [17, 9, 26, 3, 12, 21, 31, None, None, 10, 15], p = 3, q = 21
Output: 17
```

3 is on the root's left side and 21 on its right, so only the root has both below it.

**Example 3**

```
Input:  root = [17, 9, 26, 3, 12, 21, 31, None, None, 10, 15], p = 9, q = 15
Output: 9
```

15 is in the subtree of 9, and 9 is in its own subtree, so 9 is the deepest node that holds
both.

**Constraints**

- The tree has between 2 and 10^4 nodes and is at most 1,000 levels deep.
- `-10^9 <= Node.val <= 10^9`, and all values are distinct.
- `p != q`, and both values are in the tree.
