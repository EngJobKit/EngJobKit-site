Given the `root` of a binary tree and an integer `targetSum`, return the number of **downward
paths** whose values add up to `targetSum`.

A downward path starts at any node and goes down through children, one level at a time, to any
node below it (or stops right where it started: a single node is a path too). It doesn't have to
start at the root or end at a leaf, but it can never go up, so it never joins two subtrees.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [5, 1, 8, 3, 6, -2, 4], targetSum = 6
Output: 3
```

5 → 1, the single node 6, and 8 → -2 each add up to 6.

```tree
values: 5 1 8 3 6 -2 4
highlight: 5 1
caption: 5 + 1 = 6, starting at the root
---
values: 5 1 8 3 6 -2 4
highlight: 6 8 -2
caption: 6 on its own, and 8 + (-2) = 6
```

**Example 2**

```
Input:  root = [1, -1, None, 1, None, -1], targetSum = 0
Output: 4
```

The tree is a chain 1 → -1 → 1 → -1. Three paths of two nodes add up to 0, and so does the whole
chain: paths can overlap, and one can contain another.

**Example 3**

```
Input:  root = [7, 7, None, 7], targetSum = 14
Output: 2
```

The top two 7s and the bottom two 7s are two different paths, even though they share the middle
node.

**Constraints**

- The tree has between 0 and 2 * 10^4 nodes and is at most 1,000 levels deep.
- `-10^9 <= Node.val <= 10^9`
- `-1000 <= targetSum <= 1000`
