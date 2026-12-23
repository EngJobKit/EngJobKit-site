Given the `root` of a binary tree, count its **good** nodes. A node is good when no node on the
path from the root down to it holds a larger value: it is at least as large as every one of its
ancestors. The root has no ancestors, so it is always good, and a node equal to the largest
ancestor counts as good.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

**Example 1**

```
Input:  root = [5, 3, 8, 6, 4, None, 9]
Output: 4
```

5 is the root. 8 and then 9 are each the largest value so far on their path. 6 is good too:
its parent 3 is smaller, and so is 5. 3 and 4 are not, since 5 is above them.

```tree
values: 5 3 8 6 4 null 9
highlight: 5 8 6 9
caption: the good nodes: 5, 8, 6 and 9
```

**Example 2**

```
Input:  root = [2, 2, 1, None, 2]
Output: 3
```

All three 2s are good: an ancestor with an equal value does not spoil a node. 1 is below the
root's 2.

**Example 3**

```
Input:  root = [-1, -5, 0, -3]
Output: 2
```

-1 (the root) and 0 are good. -5 and -3 both have -1 above them.

**Constraints**

- The tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `-10^4 <= Node.val <= 10^4`
