Given the `root` of a binary tree, return its **diameter**: the length of the longest path
between any two nodes, counted in edges (the links between a parent and a child). The path can
go up from one node and down to another, and it does not have to pass through the root.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

**Example 1**

```
Input:  root = [4, 2, 6, 1, 3, None, 7]
Output: 4
```

The path 1 → 2 → 4 → 6 → 7 has four edges. 3 → 2 → 4 → 6 → 7 is just as long, and no path is
longer.

```tree
values: 4 2 6 1 3 null 7
highlight: 1 2 4 6 7
caption: 1 → 2 → 4 → 6 → 7: four edges
```

**Example 2**

```
Input:  root = [1, 2, None, 3, 4, 5, None, None, 6]
Output: 4
```

The longest path, 5 → 3 → 2 → 4 → 6, turns at node 2 and never reaches the root. The longest
path through the root, 1 → 2 → 3 → 5, has only three edges.

```tree
values: 1 2 null 3 4 5 null null 6
highlight: 5 3 2 4 6
caption: the longest path bends at 2, below the root
```

**Example 3**

```
Input:  root = [9]
Output: 0
```

A single node is a path with no edges.

**Constraints**

- The tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `-100 <= Node.val <= 100`
