You are given the `root` of a **binary search tree** (BST) and a number `val`. In a BST, every
value in a node's left subtree is smaller than the node's value, and every value in its right
subtree is larger.

Find the node whose value is `val` and return it, which returns the whole subtree rooted at it.
If no node holds `val`, return `None`.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. The tests write the subtree you return the same way, and `None` as `[]`.

**Example 1**

```
Input:  root = [8, 3, 12, 1, 5, 10, 15], val = 12
Output: [12, 10, 15]
```

12 > 8, so it can only be in the root's right subtree, where it is the first node. Its children
come with it.

```tree
values: 8 3 12 1 5 10 15
highlight: 12 10 15
dim: 3 1 5
caption: the subtree rooted at 12; the left half is never looked at
```

**Example 2**

```
Input:  root = [8, 3, 12, 1, 5, 10, 15], val = 6
Output: []
```

6 < 8 leads left to 3, 6 > 3 leads right to 5, and 6 > 5 leads to 5's right child, which is
missing. 6 isn't in the tree.

**Example 3**

```
Input:  root = [20, 10, 30, None, 15, 25, None, None, 18], val = 10
Output: [10, None, 15, None, 18]
```

10 has no left child, a right child 15, and 15 has a right child 18.

```tree
values: 20 10 30 null 15 25 null null 18
highlight: 10 15 18
caption: the subtree rooted at 10
```

**Constraints**

- The tree has between 1 and 5,000 nodes and is at most 1,000 levels deep.
- `1 <= Node.val <= 10^7`, and all the values are different.
- `root` is a binary search tree.
- `1 <= val <= 10^7`
