Given the `root` of a binary tree, rearrange it **in place** into a chain that looks like a linked
list: every node's `left` is `None`, and its `right` points to the next node of the chain. The
chain must visit the nodes in **pre-order**: a node, then its left subtree, then its right
subtree.

Relink the existing nodes; don't build new ones. The method returns nothing, and the tests read
the tree from `root` afterwards, in level order: the root, then each level left to right, with
`None` where a child is missing. A flattened tree is all right children, so its level order has a
`None` (the missing left child) before every value after the first.

**Example 1**

```
Input:  root = [4, 2, 7, 1, 3]
Output: [4, None, 2, None, 1, None, 3, None, 7]
```

The pre-order is 4, 2, 1, 3, 7, so that is the order of the chain.

```tree
values: 4 2 7 1 3
caption: before
---
values: 4 null 2 null 1 null 3 null 7
caption: after: 4 → 2 → 1 → 3 → 7, all right children
```

**Example 2**

```
Input:  root = [8, None, 5, 6]
Output: [8, None, 5, None, 6]
```

6 is 5's left child. Pre-order visits it right after 5, so it becomes 5's right child.

**Example 3**

```
Input:  root = []
Output: []
```

**Constraints**

- The tree has between 0 and 2 × 10^4 nodes and is at most 1,000 levels deep.
- `-100 <= Node.val <= 100`
- Can you do it with O(1) extra space?
