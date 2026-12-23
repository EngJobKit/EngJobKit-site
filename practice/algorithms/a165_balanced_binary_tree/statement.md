Given the `root` of a binary tree, return `True` if it is **height-balanced**: at every node, the
heights of the left and right subtrees differ by at most one. The height of a subtree is the
number of nodes on its longest downward path, and an empty subtree has height 0.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

**Example 1**

```
Input:  root = [5, 3, 8, 1, 4, None, 9, None, 2]
Output: True
```

Node 1 has subtrees of heights 0 and 1, node 8 the same, node 3 has 2 and 1, and the root has 3
and 2. No node's two sides differ by more than one.

```tree
values: 5 3 8 1 4 null 9 null 2
highlight: 5 3
caption: the root's sides have heights 3 and 2; node 3's have 2 and 1
```

**Example 2**

```
Input:  root = [1, 2, 3, 4, None, None, 5, 6, None, None, 7]
Output: False
```

Both of the root's subtrees have height 3, so the root itself is fine. But node 2 has a left
subtree of height 2 (4 and 6) and no right subtree, and node 3 has the same problem on the other
side.

```tree
values: 1 2 3 4 null null 5 6 null null 7
highlight: 2 3
caption: 2 and 3 each have sides of heights 2 and 0
```

**Example 3**

```
Input:  root = [7, 6, None, 5]
Output: False
```

The root's left subtree has height 2 and its right subtree is empty.

**Example 4**

```
Input:  root = []
Output: True
```

An empty tree has no node whose sides could differ.

**Constraints**

- The tree has between 0 and 5,000 nodes and is at most 1,000 levels deep.
- `-10^4 <= Node.val <= 10^4`
