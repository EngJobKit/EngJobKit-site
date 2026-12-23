Given the `root` of a binary tree, return the length of its longest **zigzag path**.

A zigzag path starts at any node and first steps down to that node's left or right child. After
that it keeps stepping down, switching sides at every step: after a step to the left the next one
goes right, and after a step to the right the next one goes left. The path's **length** is the
number of steps it takes, so a node on its own is a zigzag path of length 0.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [5, 3, 8, None, 6, None, None, 2]
Output: 3
```

5 → 3 steps left, 3 → 6 steps right, 6 → 2 steps left. From 2 the path would have to step
right, but 2 has no children.

```tree
values: 5 3 8 null 6 null null 2
highlight: 5 3 6 2
caption: left, right, left: three steps
```

**Example 2**

```
Input:  root = [1, None, 2, None, 3, 4, None, None, 5, 6]
Output: 4
```

2 → 3 → 4 → 5 → 6 goes right, left, right, left. The path can't start at 1: 1 → 2 is a step to
the right, and so is 2 → 3, so no zigzag uses both.

```tree
values: 1 null 2 null 3 4 null null 5 6
highlight: 2 3 4 5 6
caption: the longest zigzag starts at 2, not at the root
```

**Example 3**

```
Input:  root = [7]
Output: 0
```

A single node has nowhere to step.

**Constraints**

- The tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `1 <= Node.val <= 100`
