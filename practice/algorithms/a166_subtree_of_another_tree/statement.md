Given the roots of two binary trees, `root` and `subRoot`, return `True` if `subRoot` appears in
`root` as a **subtree**: some node of `root` together with **all** of its descendants has exactly
the same shape and values as `subRoot`. A tree counts as a subtree of itself.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

**Example 1**

```
Input:  root = [6, 4, 9, 2, 5, None, 11], subRoot = [4, 2, 5]
Output: True
```

The node holding 4, with its children 2 and 5, is an exact copy of `subRoot`.

```tree
values: 6 4 9 2 5 null 11
highlight: 4 2 5
caption: root: the subtree at 4 matches
---
values: 4 2 5
caption: subRoot
```

**Example 2**

```
Input:  root = [6, 4, 9, 2, 5, None, 11, None, None, 3], subRoot = [4, 2, 5]
Output: False
```

The subtree at 4 now includes 3, the left child of 5. A subtree takes every descendant with it,
so it no longer matches.

```tree
values: 6 4 9 2 5 null 11 null null 3
highlight: 4 2 5 3
caption: the subtree at 4 has four nodes; subRoot has three
```

**Example 3**

```
Input:  root = [3, 3, 3, None, None, 1, 2], subRoot = [3, 1, 2]
Output: True
```

The root and its left child hold 3 but have the wrong children. The right child's subtree
matches.

**Constraints**

- `root` has between 1 and 2,000 nodes and `subRoot` between 1 and 1,000.
- Each tree is at most 1,000 levels deep.
- `-10^4 <= Node.val <= 10^4`
