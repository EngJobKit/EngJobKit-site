Given the `root` of a binary tree and a number `targetSum`, return every **root-to-leaf path**
whose values add up to `targetSum`. A root-to-leaf path starts at the root and goes down to a
leaf, a node with no children. Write each path as the list of its values from the root down; the
paths themselves may come in any order.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [4, 2, 7, 3, 1, -2, 5, None, None, 2], targetSum = 9
Output: [[4, 2, 3], [4, 2, 1, 2], [4, 7, -2]]
```

4 + 2 + 3, 4 + 2 + 1 + 2 and 4 + 7 + (-2) all make 9. The fourth path, 4 + 7 + 5, makes 16.

```tree
values: 4 2 7 3 1 -2 5 null null 2
highlight: 4 2 1
caption: one of the three: 4 → 2 → 1 → 2 adds up to 9
```

**Example 2**

```
Input:  root = [5, 3, 1, None, None, 4], targetSum = 6
Output: []
```

5 + 1 is 6, but 1 isn't a leaf: its path continues to 4 and adds up to 10. The other path, 5 + 3,
makes 8.

**Example 3**

```
Input:  root = [], targetSum = 0
Output: []
```

An empty tree has no paths at all, so not even a sum of 0 is reached.

**Constraints**

- The tree has between 0 and 5,000 nodes and is at most 1,000 levels deep.
- `-1000 <= Node.val <= 1000`
- `-1000 <= targetSum <= 1000`
