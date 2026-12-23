Given the `root` of a binary tree and an integer `targetSum`, return `True` if some path from the
root down to a **leaf** has values that add up to `targetSum`. A leaf is a node with no
children; a path that stops at a node with a child doesn't count.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [3, 9, -2, None, None, 6, 1], targetSum = 7
Output: True
```

The three root-to-leaf paths add up to 3 + 9 = 12, 3 + (-2) + 6 = 7 and 3 + (-2) + 1 = 2. The
second one matches.

```tree
values: 3 9 -2 null null 6 1
highlight: 3 -2 6
caption: 3 + (-2) + 6 = 7
```

**Example 2**

```
Input:  root = [3, 9, -2, None, None, 6, 1], targetSum = 1
Output: False
```

3 + (-2) = 1, but -2 has children, so that path doesn't end at a leaf. None of the full paths
(12, 7 and 2) adds up to 1.

**Example 3**

```
Input:  root = [], targetSum = 0
Output: False
```

An empty tree has no root-to-leaf paths at all.

**Constraints**

- The tree has between 0 and 10^4 nodes and is at most 1,000 levels deep.
- `-1000 <= Node.val <= 1000`
- `-10^6 <= targetSum <= 10^6`
