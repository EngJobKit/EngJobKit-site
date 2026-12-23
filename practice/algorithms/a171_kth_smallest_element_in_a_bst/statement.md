Given the `root` of a **binary search tree** (BST) and an integer `k`, return the `k`-th smallest
value in the tree, counting from 1 (so `k = 1` asks for the smallest). In a BST, at every node,
all values in the left subtree are smaller than the node's value and all values in the right
subtree are larger. All values are distinct.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

**Example 1**

```
Input:  root = [12, 6, 18, 3, 9, 15, None, None, 4], k = 3
Output: 6
```

In increasing order the values are 3, 4, 6, 9, 12, 15, 18, and the third is 6.

```tree
values: 12 6 18 3 9 15 null null 4
highlight: 3 4 6
caption: the three smallest: 3, 4, 6
```

**Example 2**

```
Input:  root = [12, 6, 18, 3, 9, 15, None, None, 4], k = 7
Output: 18
```

The tree has seven values, so the seventh smallest is the largest.

**Example 3**

```
Input:  root = [40, 30, None, 20, None, 10], k = 1
Output: 10
```

Each node is the left child of the one above, so the smallest value is at the bottom.

**Constraints**

- The tree has `n` nodes, `1 <= k <= n <= 10^4`, and is at most 1,000 levels deep.
- `0 <= Node.val <= 10^4`, and all values are distinct.
