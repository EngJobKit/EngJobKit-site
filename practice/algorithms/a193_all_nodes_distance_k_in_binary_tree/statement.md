Given the `root` of a binary tree, the value `target` of one of its nodes, and a number `k`,
return the values of all the nodes that are exactly `k` edges away from the target node, in any
order.

Distance is measured along the tree's links in either direction, so a path may go up through
parents as well as down through children.

All the values in the tree are different, so `target` identifies one node. (The usual version of
this problem passes a reference to the target node instead; here it is its value.)

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [6, 2, 9, 0, 4, 7, None, None, None, 3, 5, None, 8], target = 2, k = 2
Output: [3, 5, 9]
```

Going down from 2: 2 → 4 → 3 and 2 → 4 → 5. Going up: 2 → 6 → 9. The child 0 is only one edge
away.

```tree
values: 6 2 9 0 4 7 null null null 3 5 null 8
highlight: 3 5 9
caption: the nodes two edges from 2: two below it, one up and over the root
```

**Example 2**

```
Input:  root = [6, 2, 9, 0, 4, 7, None, None, None, 3, 5, None, 8], target = 8, k = 4
Output: [2]
```

The path 8 → 7 → 9 → 6 → 2 climbs three levels to the root and comes down the other side. No
other node is four edges from 8.

**Example 3**

```
Input:  root = [1], target = 1, k = 3
Output: []
```

No node is that far away.

**Constraints**

- The tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `0 <= Node.val <= 10^4`, and all the values are different.
- `target` is the value of a node in the tree.
- `0 <= k <= 1000`
