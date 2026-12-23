A **path** in a binary tree is a sequence of nodes where each pair of neighbours is joined by an
edge (a parent and its child), and no node appears twice. It has at least one node, it does not
have to pass through the root, and it can go up from one node and then down into another branch,
but it can't split in two. Its **sum** is the total of its values.

Given the `root` of a non-empty binary tree, return the largest sum of any path.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [4, 2, 7, None, None, -3, 5]
Output: 18
```

The path 2 → 4 → 7 → 5 goes up from 2 to the root and down the other side. Adding -3 would only
lower the sum (and 7 can't continue to both -3 and 5).

```tree
values: 4 2 7 null null -3 5
highlight: 2 4 7 5
caption: 2 + 4 + 7 + 5 = 18
```

**Example 2**

```
Input:  root = [-5, 6, -2, 3, 8]
Output: 17
```

The best path, 3 → 6 → 8, stays inside the left subtree. Extending it through the root would add
-5.

```tree
values: -5 6 -2 3 8
highlight: 3 6 8
caption: 3 + 6 + 8 = 17, without the root
```

**Example 3**

```
Input:  root = [-4, -7, -2]
Output: -2
```

Every value is negative, so the best path is the single largest node.

**Constraints**

- The tree has between 1 and 3 × 10^4 nodes and is at most 1,000 levels deep.
- `-1000 <= Node.val <= 1000`
